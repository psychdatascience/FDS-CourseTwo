*Reading for Tutorial 17: Neural networks II, convolutional neural networks from scratch. Optional: this reading is not required, but it will help you understand the material and prepare for the in-class exercise.*

# Neural Networks II: How Brains and Machines Learned to See

In Tutorial 17 you build a **convolutional neural network (CNN)** that tells cats, dogs and birds apart in small pictures. Every piece of it, the sliding filters, the pooling and the softmax, has a history that starts in a neuroscience laboratory. This reading tells that story, adds a few code examples to play with, and prepares you for the in-class exercise.

## Pictures are grids of numbers

A digital picture is a grid of numbers, one per pixel. The first digital image was scanned in 1957 by **Russell Kirsch** at the US National Bureau of Standards: a small photograph of his infant son. For a grey-scale picture, each number says how bright that pixel is. The trouble for an ordinary network (the multilayer perceptron of Tutorial 16) is that even a small picture has hundreds of numbers, and the network does not know which pixels are next to each other, or that a cat is still a cat when it moves two pixels to the left.

## Hubel and Wiesel: neurons that see edges

In the late 1950s and early 1960s the neurophysiologists **David Hubel** and **Torsten Wiesel** recorded the activity of single neurons in the visual cortex of cats while showing them simple patterns of light. Their key discoveries (Hubel & Wiesel, 1959 and 1962, in the *Journal of Physiology*) were:

- **Simple cells** respond to an edge or bar of one orientation, in one small region of the visual field, the neuron's **receptive field**.
- **Complex cells** respond to an edge of the same orientation anywhere within a larger region: they care *what* is there more than exactly *where*.
- The cortex covers every location with detectors of every orientation, organised in an orderly way.

Even earlier, Stephen Kuffler (1953) had described **centre-surround** cells in the cat's retina, excited by light in a small centre and inhibited by light around it. Hubel and Wiesel shared the 1981 Nobel Prize in Physiology or Medicine for their discoveries about information processing in the visual system.

In a CNN, a **filter** that slides over the picture is the counterpart of a simple cell: the same small detector applied at every location. **Max pooling**, which keeps the strongest response in each block, does what a complex cell does: it reports that an edge is present somewhere in a region.

## From the Neocognitron to LeNet

In 1980 **Kunihiko Fukushima** turned Hubel and Wiesel's two cell types into a computer model, the **Neocognitron**: alternating layers of local feature detectors and pooling units, stacked so that later layers respond to more complex shapes. The Neocognitron did not yet learn with backpropagation.

That step came from **Yann LeCun** and colleagues at Bell Labs. In 1989 they trained a convolutional network with backpropagation to read handwritten ZIP codes for the US Postal Service. Their later network, **LeNet-5** (LeCun, Bottou, Bengio & Haffner, 1998), read handwritten digits on bank cheques. The same group released **MNIST**, a dataset of 70,000 handwritten digits that became the standard first test for image classifiers.

## ImageNet, AlexNet and the deep-learning era

For many years computer-vision researchers designed filters by hand. The 3 × 3 edge filter you use in the tutorial was presented by **Irwin Sobel** and **Gary Feldman** in 1968. Learned filters needed two things that arrived around 2010: lots of labelled pictures and fast hardware.

The pictures came from **ImageNet**, a dataset of millions of labelled photographs organised by **Fei-Fei Li** and colleagues (Deng et al., 2009). The hardware came from graphics cards (GPUs), built for video games, which turned out to be very good at the many multiplications a CNN needs. In 2012 **AlexNet**, a deep CNN by Alex Krizhevsky, Ilya Sutskever and Geoffrey Hinton, trained on two gaming GPUs, won the ImageNet competition with far fewer errors than any previous method. That result is usually taken as the start of the deep-learning era. LeNet-5 had about 60,000 weights; AlexNet had about 60 million. The CNN of the tutorial has about 2,500, but the ingredients are the same.

## Links to psychology and neuroscience

The influence has flowed in both directions. CNNs were inspired by the visual cortex, and trained CNNs are now used as models of it: Yamins and colleagues (2014) showed that the inner layers of a CNN trained to recognise objects predict the responses of neurons in the monkey's ventral visual stream remarkably well. Psychologists also compare CNNs with people. For example, many standard CNNs rely more on texture than on shape when classifying objects, while people rely more on shape, a difference that has led to new ways of training networks.

One more link: the **softmax** at the end of the network, which turns scores into probabilities, has the same form as **Luce's choice axiom** from mathematical psychology (Luce, 1959): the probability of choosing an option is its strength divided by the total strength of all options. With strengths equal to $e^{\text{score}}$, Luce's rule is the softmax.

## The tools

You build the CNN in **NumPy**: a convolution is a pair of loops over positions, with an element-by-element product and a sum at each position. In section 8 you rebuild it in **PyTorch**, whose `nn.Conv2d` and `nn.MaxPool2d` layers do the same arithmetic, much faster, and whose autograd computes the gradients. Like your own code, `nn.Conv2d` does not flip the kernel; mathematicians would call this operation a *cross-correlation*, but deep learning calls it a convolution anyway.

## More code examples

**Convolution in one dimension: smoothing reaction times.** Convolution is not only for pictures. Sliding an averaging filter along a series of reaction times smooths out trial-to-trial noise. The output is shorter than the input, because the filter must fit entirely inside the data.

```python
import numpy as np

rng = np.random.default_rng(0)
rt = 450 + 30 * np.sin(np.arange(20) / 3) + rng.normal(0, 25, 20)   # 20 trials, ms
kernel = np.ones(5) / 5                                             # average of 5 trials

smooth = np.array([np.sum(rt[i:i + 5] * kernel) for i in range(len(rt) - 5 + 1)])
print('raw   :', rt.round(0)[:8])
print('smooth:', smooth.round(0)[:8])
print('lengths:', len(rt), '->', len(smooth))
```

**A diagonal-line detector.** The pattern of numbers in a kernel decides what it responds to. This kernel has positive numbers on its main diagonal and negative numbers elsewhere, so it responds most strongly to a line running from top left to bottom right.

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

**Max pooling forgives small shifts.** Moving a feature by one pixel changes the feature map, but often leaves the pooled map unchanged. This is the complex-cell idea: what matters is that the feature is somewhere in the block.

```python
import numpy as np

def pool(fmap, size=2):
    r, c = fmap.shape[0] // size, fmap.shape[1] // size
    return fmap[:r * size, :c * size].reshape(r, size, c, size).max(axis=(1, 3))

a = np.zeros((4, 4)); a[0, 0] = 1     # a feature at the top-left
b = np.zeros((4, 4)); b[1, 1] = 1     # the same feature, one pixel down and right
print('maps equal?  ', np.array_equal(a, b))
print('pooled equal?', np.array_equal(pool(a), pool(b)))
```

**Softmax as Luce's choice rule.** Turning three scores into probabilities. Making all scores larger by the same amount does not change the probabilities; making the differences larger makes the choice more confident.

```python
import numpy as np

def softmax(s):
    e = np.exp(s - s.max())        # subtracting the max avoids huge numbers
    return e / e.sum()

scores = np.array([2.0, 1.0, 0.1])
print(softmax(scores).round(3))
print(softmax(scores + 10).round(3))   # same probabilities
print(softmax(scores * 3).round(3))    # more confident
```

## Getting ready for the in-class exercise

**Reading a kernel.** Before you use a kernel, print it and look at where its negative and positive numbers are. Where the image matches the pattern of positive numbers, the response is large and positive; where it matches the negative pattern, large and negative; on a flat region, a kernel whose numbers add up to 0 gives 0. A kernel whose numbers are all positive and add up to 1 computes a weighted **average** of the neighbourhood. NumPy helps you turn kernels: `K.T` swaps rows and columns, and `np.rot90(K)` rotates by 90 degrees. Try them on a kernel that is not the Sobel kernel, and notice that the two results are not the same:

```python
import numpy as np

K = np.array([[ 3,  2,  1],
              [ 0,  0,  0],
              [-1, -2, -3]])
print(K.T)
print(np.rot90(K))
print('sum of K:', K.sum())
```

**Element-by-element versus matrix product.** In a convolution, `patch * kernel` multiplies matching positions and `np.sum(...)` adds the products. This is not `patch @ kernel`, the matrix product, which gives a different result:

```python
import numpy as np

patch = np.array([[1, 2], [3, 4]])
k = np.array([[0, 1], [1, 0]])
print('patch * k:\n', patch * k, '\nsum:', np.sum(patch * k))
print('patch @ k:\n', patch @ k)
```

**How big is the output?** A 3 × 3 window fits in a picture only where all nine of its pixels are inside. In a 6 × 6 picture the window's top-left corner can be in rows 0 to 3 and columns 0 to 3, so the output is 4 × 4. Work out the number of positions the same way for any picture and kernel size, and check it with `.shape`.

**Summarising blocks with `axis`.** NumPy's `.max()` and `.mean()` accept `axis=`, which says which directions to summarise over. After the reshape trick of `max_pool`, axes 1 and 3 run *inside* each block. Here is the effect of `axis` on a small table of scores:

```python
import numpy as np

t = np.array([[1, 5, 2],
              [7, 0, 3]])
print('max of each column:', t.max(axis=0))
print('mean of each row  :', t.mean(axis=1))
print('max of everything :', t.max())
```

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

**Counting parameters.** A filter's weights do not depend on the size of the picture: a 3 × 3 filter has 9 weights (plus a bias) whether the picture is 20 or 2,000 pixels wide. The fully connected layer is different: it needs one weight for every number in the flattened feature maps, for every output. When you count, write the shape of each array, multiply to get its size, and check with `.size`. As a different example, a filter bank of 5 filters of size 4 × 4 and a dense layer from a 6 × 6 × 5 stack to 2 outputs:

```python
import numpy as np

K = np.zeros((4, 4, 5)); kb = np.zeros(5)
W = np.zeros((6 * 6 * 5, 2)); b = np.zeros(2)
print('filters:', K.size + kb.size, ' dense:', W.size + b.size)
```

**Explaining in your own words.** Follow one picture through the network in order: pixels, filters, feature maps, pooling, the final scores and the softmax, and say in one plain sentence what each step adds.

## Key ideas

- Hubel and Wiesel found simple cells (oriented edge detectors) and complex cells (the same detectors, tolerant to position); CNN filters and pooling copy that design.
- Fukushima's Neocognitron (1980) stacked these layers; LeCun's networks (1989, 1998) trained them with backpropagation.
- ImageNet and GPUs made AlexNet (2012) possible and started the deep-learning era.
- A convolution slides a small kernel over an image, multiplying element by element and summing; the output is smaller than the input unless the image is padded.
- Pooling summarises blocks and forgives small shifts; softmax turns scores into probabilities, like Luce's choice rule.
- Filters have few parameters because they are shared across all positions.

## Further reading

- Hubel, D. H., & Wiesel, T. N. (1962). Receptive fields, binocular interaction and functional architecture in the cat's visual cortex. *Journal of Physiology*, 160, 106–154. https://doi.org/10.1113/jphysiol.1962.sp006837
- Fukushima, K. (1980). Neocognitron: a self-organizing neural network model for a mechanism of pattern recognition unaffected by shift in position. *Biological Cybernetics*, 36, 193–202.
- LeCun, Y., Bottou, L., Bengio, Y., & Haffner, P. (1998). Gradient-based learning applied to document recognition. *Proceedings of the IEEE*, 86, 2278–2324. https://doi.org/10.1109/5.726791
- Krizhevsky, A., Sutskever, I., & Hinton, G. E. (2012). ImageNet classification with deep convolutional neural networks. *Advances in Neural Information Processing Systems* 25.
- Yamins, D. L. K., et al. (2014). Performance-optimized hierarchical models predict neural responses in higher visual cortex. *PNAS*, 111, 8619–8624. https://doi.org/10.1073/pnas.1403112111
- PyTorch documentation for `nn.Conv2d`: https://pytorch.org/docs/stable/generated/torch.nn.Conv2d.html
