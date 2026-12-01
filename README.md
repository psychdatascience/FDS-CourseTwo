# FDS-CourseTwo: Foundations of Data Science II

The second course in data science for psychology students (**FDS-II, PSY 371F**). It reviews the tools of the first course and then moves on to data wrangling, simulation, regression, machine learning, time series, SQL and AI, ending with a seven-part series that builds neural networks from scratch.

Everything is taught through **Jupyter notebooks** that you run, change and extend yourself.

---

## Getting started

1. **Get the material.** Clone the repository (Tutorials 2 and 3 show how), or use **Code → Download ZIP** on GitHub:
   ```bash
   git clone https://github.com/psychdatascience/FDS-CourseTwo.git
   cd FDS-CourseTwo
   ```
2. **Install Python.** The simplest route is [Anaconda](https://www.anaconda.com/download), which includes Jupyter and most of the libraries used here.
3. **Install the libraries** if you do not use Anaconda:
   ```bash
   pip install jupyterlab numpy matplotlib pandas seaborn scikit-learn
   ```
   A few tutorials need extras: `openai` (Tutorials 23 and 27, plus an API key) and `wordcloud` (one example).
4. **Open the notebooks:**
   ```bash
   jupyter lab
   ```
   Run a notebook **from the top** (**Run → Run All Cells**, or one cell at a time with Shift-Enter): later cells use variables defined in earlier ones.

---

## How the files are named

Each tutorial has a number and a short name, `tuNN_Topic`. Most come in several versions:

| file | what it is |
|---|---|
| `tuNN_Topic.ipynb` | the tutorial, with exercises for you to complete |
| `tuNN_Topic_S.ipynb` | the same tutorial with the **solutions** filled in and the outputs shown |
| `tuNN_Topic_HW.ipynb` | the **homework** |
| `tuNN_Topic_HWS.ipynb` or `_HW_S` | the homework **solutions** |
| `tuNN_re_...` | a **review** of material from the first course |
| `.md` / `.pdf` | tutorials done in the terminal or in a database tool rather than in Python |

Try the exercises yourself before opening a solutions file.

---

## The tutorials

The full list, with dates, is in [TutorialList.md](TutorialList.md).

### Tools of the trade
| # | tutorial |
|---|---|
| 1 | [Using the terminal](tu01_re_terminalExercise.ipynb) |
| 2 | [Git and GitHub](tu02_re_GitGitHubExercise.md) ([commands](tu02_re_gitCommandsRef.md), [glossary](tu02_re_gitGlossary.md)) |
| 3 | [Git branches](tu03_re_gitBranchingExercise.md) ([commands](tu03_re_gitBranchCommandsRef.md)) |
| 4 | [Jupyter notebooks](tu04_re_Python_Notebook_Review.ipynb) |

### Python review
| # | tutorial |
|---|---|
| 5 | [Objects and variables](tu05_re_Python_Variable_Review.ipynb) |
| 6 | [Ifs, loops and functions](tu06_re_IfsLoopsFunctions.ipynb) |
| 7 | [NumPy](tu07_re_BasicNumpy.ipynb) |

### Visualisation
| # | tutorial |
|---|---|
| 8 | [Matplotlib](tu08_re_MatPlotLib.ipynb) |
| 9 | [Multi-panel figures](tu09_multiAxesFigs.ipynb) |
| 10 | [Multi-panel figures II](tu10_multiAxesFigs_2.ipynb) |
| 12 | [Seaborn](tu12_SeabornReview.ipynb) |

### Working with data
| # | tutorial |
|---|---|
| 11 | [Pandas](tu11_re_PandasReview.ipynb) |
| 13 | [Data wrangling](tu13_DataWrangling.ipynb) |
| 14 | [Data wrangling II](tu14_DataWranglingII.ipynb) |
| 15 | [Data wrangling III](tu15_DataWranglingIII.ipynb) |

### Models, simulation and machine learning
| # | tutorial |
|---|---|
| 16 | [Simulations](tu16_SimulationsI.ipynb) |
| 16.5 | [Optimization](tu16o5_Optimization.ipynb) |
| 17 | [Linear regression](tu17_LinearRegression_I.ipynb) |
| 18 | [Linear regression II](tu18_LinearRegression_II.ipynb) |
| 19 | [Machine learning: training and test sets, linear predictors, nearest neighbours](tu19_MachineLearningI.ipynb) |
| 20 | [Machine learning II: SVMs, PCA, naive Bayes](tu20_MachineLearningII.ipynb) |
| 21 | [Time series](tu21_TimeSeries_I.ipynb) |
| 22 | [Time series II](tu22_TimeSeries_II.ipynb) |

### Databases
| # | tutorial |
|---|---|
| 24 | [SQL I: databases and queries](tu24_Intro2SQL.md) |
| 25 | [SQL II: SQLiteStudio, advanced queries](tu25_SQLII_InClass.md) |
| 26 | [SQL III: SQLite from Python](tu26_SQL_From_Python.ipynb) |

### Artificial intelligence
| # | tutorial |
|---|---|
| 23 | [Talking to machines: large language models through the API](tu23_Introduction_to_AI_using_Python.ipynb) |
| 27 | [Data from AI](tu27_intro_to_DataFromAI.ipynb) |

### Neural networks from scratch

Seven tutorials that build every major kind of neural network **with nothing but NumPy**, so that no step is hidden. Each section opens with an introduction, an analogy and a note on its history (much of which comes from psychology), and each tutorial ends with the whole network written in a handful of lines.

| # | tutorial | the idea in one picture |
|---|---|---|
| 28 | [Multilayer perceptron](tu28_NeuralNetworks_PaperSheet.ipynb) | each neuron folds a sheet of paper until it hugs the data |
| 29 | [Convolutional networks](tu29_ConvolutionalNeuralNetworks.ipynb) | small stencils slide over a picture, like the visual cortex's edge detectors |
| 30 | [Autoencoders](tu30_Autoencoders.ipynb) | describing a drawing over the phone with only two numbers |
| 31 | [Recurrent networks](tu31_RecurrentNeuralNetworks.ipynb) | reading with a working memory; finding words in a stream of letters |
| 32 | [Attention and transformers](tu32_Transformers.ipynb) | a cocktail party where every word listens to the others |
| 33 | [Reinforcement learning](tu33_ReinforcementLearning.ipynb) | learning from rewards, from a rat in a maze to dopamine neurons |
| 34 | [Diffusion models](tu34_DiffusionModels.ipynb) | a drop of ink in water, played backwards |

They are meant to be done in order: each one reuses ideas from the ones before, and the last shows how an image generator is assembled from the networks of Tutorials 29, 30 and 32.

---

## Final project

Students work in groups of two or three on a project of their choice: analysing a public dataset or simulating a phenomenon. See the [final project guidelines](FDSIIFinalProjectGuidelines.md).

---

## Also in this repository

| folder or file | contents |
|---|---|
| [`data/`](data) | datasets used in the tutorials (Titanic, bicycle counts, cancer data, SQLite databases, ...) |
| [`images/`](images) | figures used in the tutorials |
| [`StudentCodeTesting/`](StudentCodeTesting) | small example scripts for testing code |
| [`Other/`](Other) | additional material |
| [`TutorialList.md`](TutorialList.md) | the complete list of tutorials and topic notes |

---

## License

The course material is released under the [MIT License](LICENSE) by Psychological Data Science.
