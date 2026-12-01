# Foundations of Psychological Data Science II

The second course in data science for psychology students (**FDS-II, PSY 371F**). It starts by reviewing the tools of the first course, then covers data wrangling, simulation, regression, machine learning, time series, databases and AI, and ends with a seven-part series that builds every major kind of neural network from scratch.

Everything is taught through **Jupyter notebooks**: short explanations, code you run and change yourself, and exercises with solutions.

**Part of a two-course series:** [Foundations of Psychological Data Science I](https://github.com/psychdatascience/FDS-CourseOne), which starts from zero (Jupyter, Git, Python, NumPy, pandas) → this course.

![YOURLIFE_1](https://user-images.githubusercontent.com/2119795/148850045-ebc1c54e-bf78-4f36-a0fd-adbb0e42fb7b.png)

## What you will be able to do

- work like a data scientist: the terminal, Git and GitHub, Jupyter;
- load, clean, reshape and combine real datasets with pandas;
- make clear single and multi-panel figures with matplotlib and seaborn;
- simulate a process, fit a regression and judge its fit;
- train and evaluate machine-learning models, and recognise overfitting;
- analyse time series and query databases with SQL;
- use large language models from Python;
- explain, and write from scratch, the neural networks behind modern AI.

## Course map

```mermaid
flowchart LR
    A[Tools<br/>terminal, Git, Jupyter<br/>Tutorials 1-4] --> B[Python review<br/>NumPy<br/>Tutorials 5-7]
    B --> C[Visualisation<br/>matplotlib, seaborn<br/>Tutorials 8-10, 12]
    B --> D[Working with data<br/>pandas, wrangling<br/>Tutorials 11, 13-15]
    C --> E[Models<br/>simulation, regression<br/>Tutorials 16-18]
    D --> E
    E --> F[Machine learning<br/>Tutorials 19-20]
    E --> G[Time series<br/>Tutorials 21-22]
    D --> H[Databases<br/>SQL<br/>Tutorials 24-26]
    F --> I[AI<br/>language models<br/>Tutorials 23, 27]
    F --> J[Neural networks<br/>from scratch<br/>Tutorials 28-34]
    G --> J
```

---

## Getting started

### Option 1: in your browser, nothing to install

Click an **Open in Colab** badge in the tables below: the notebook opens in Google Colab and runs on Google's computers (a Google account is needed). The neural-network tutorials (28 to 34) need nothing else.

Tutorials that read files from the [`tutorials/data/`](tutorials/data) folder need a copy of the repository. In the first cell of the Colab notebook, run:

```python
!git clone https://github.com/psychdatascience/FDS-CourseTwo.git
%cd FDS-CourseTwo/tutorials
```

### Option 2: on your own computer (recommended for the course)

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

### Working through a tutorial

1. **Run it from the top** (**Run → Run All Cells**, or one cell at a time with Shift-Enter): later cells use variables defined in earlier ones. A `NameError` usually means an earlier cell has not been run.
2. **Read, then change things.** Edit a number, re-run the cell and see what happens: that is the fastest way to understand the code.
3. **Predict before you run.** Before each exercise, guess the result; the surprises are where the learning happens.
4. **Check your work** against the solutions file only after you have tried.

---

## How the files are named

All tutorials are in the [`tutorials/`](tutorials) folder, together with the `data/` and `images/` they use. Each tutorial has a number and a short name, `tuNN_Topic`. Most come in several versions:

| file | what it is |
|---|---|
| `tuNN_Topic.ipynb` | the tutorial, with exercises for you to complete |
| `tuNN_Topic_S.ipynb` | the same tutorial with the **solutions** filled in and the outputs shown |
| `tuNN_Topic_HW.ipynb` | the **homework** |
| `tuNN_Topic_HW_S.ipynb` | the homework **solutions** |
| `tuNN_re_...` | a **review** of material from the first course |
| `.md` / `.pdf` | tutorials done in the terminal or in a database tool rather than in Python |

---

## The tutorials

The complete list, with topic notes, is in [TutorialList.md](TutorialList.md).

### Tools of the trade

| # | tutorial | solutions | run online |
|---|---|---|---|
| 1 | [Using the terminal](tutorials/tu01_re_Terminal.ipynb) |  | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/psychdatascience/FDS-CourseTwo/blob/main/tutorials/tu01_re_Terminal.ipynb) |
| 2 | [Git and GitHub](tutorials/tu02_re_GitGitHub.md) |  |  |
| 3 | [Git branches](tutorials/tu03_re_GitBranches.md) |  |  |
| 4 | [Jupyter notebooks](tutorials/tu04_re_JupyterNotebooks.ipynb) |  | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/psychdatascience/FDS-CourseTwo/blob/main/tutorials/tu04_re_JupyterNotebooks.ipynb) |

Reference sheets: [Git commands](tutorials/tu02_re_GitCommands.md), [Git glossary](tutorials/tu02_re_GitGlossary.md), [branch commands](tutorials/tu03_re_GitBranchCommands.md).

### Python review

| # | tutorial | solutions | run online |
|---|---|---|---|
| 5 | [Objects and variables](tutorials/tu05_re_PythonVariables.ipynb) |  | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/psychdatascience/FDS-CourseTwo/blob/main/tutorials/tu05_re_PythonVariables.ipynb) |
| 6 | [Ifs, loops and functions](tutorials/tu06_re_IfsLoopsFunctions.ipynb) |  | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/psychdatascience/FDS-CourseTwo/blob/main/tutorials/tu06_re_IfsLoopsFunctions.ipynb) |
| 7 | [NumPy](tutorials/tu07_re_Numpy.ipynb) |  | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/psychdatascience/FDS-CourseTwo/blob/main/tutorials/tu07_re_Numpy.ipynb) |

### Visualisation

| # | tutorial | solutions | run online |
|---|---|---|---|
| 8 | [Matplotlib](tutorials/tu08_re_Matplotlib.ipynb) |  | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/psychdatascience/FDS-CourseTwo/blob/main/tutorials/tu08_re_Matplotlib.ipynb) |
| 9 | [Multi-panel figures](tutorials/tu09_MultiPanelFigures.ipynb) |  | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/psychdatascience/FDS-CourseTwo/blob/main/tutorials/tu09_MultiPanelFigures.ipynb) |
| 10 | [Multi-panel figures II](tutorials/tu10_MultiPanelFiguresII.ipynb) | [solutions](tutorials/tu10_MultiPanelFiguresII_S.ipynb) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/psychdatascience/FDS-CourseTwo/blob/main/tutorials/tu10_MultiPanelFiguresII.ipynb) |
| 12 | [Seaborn](tutorials/tu12_Seaborn.ipynb) | [solutions](tutorials/tu12_Seaborn_S.ipynb) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/psychdatascience/FDS-CourseTwo/blob/main/tutorials/tu12_Seaborn.ipynb) |

### Working with data

| # | tutorial | solutions | run online |
|---|---|---|---|
| 11 | [Pandas](tutorials/tu11_re_Pandas.ipynb) | [solutions](tutorials/tu11_re_Pandas_S.ipynb) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/psychdatascience/FDS-CourseTwo/blob/main/tutorials/tu11_re_Pandas.ipynb) |
| 13 | [Data wrangling](tutorials/tu13_DataWrangling.ipynb) | [solutions](tutorials/tu13_DataWrangling_S.ipynb) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/psychdatascience/FDS-CourseTwo/blob/main/tutorials/tu13_DataWrangling.ipynb) |
| 14 | [Data wrangling II](tutorials/tu14_DataWranglingII.ipynb) | [solutions](tutorials/tu14_DataWranglingII_S.ipynb) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/psychdatascience/FDS-CourseTwo/blob/main/tutorials/tu14_DataWranglingII.ipynb) |
| 15 | [Data wrangling III](tutorials/tu15_DataWranglingIII.ipynb) | [solutions](tutorials/tu15_DataWranglingIII_S.ipynb) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/psychdatascience/FDS-CourseTwo/blob/main/tutorials/tu15_DataWranglingIII.ipynb) |

### Models, simulation and machine learning

| # | tutorial | solutions | run online |
|---|---|---|---|
| 16 | [Simulations](tutorials/tu16_Simulations.ipynb) | [solutions](tutorials/tu16_Simulations_S.ipynb) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/psychdatascience/FDS-CourseTwo/blob/main/tutorials/tu16_Simulations.ipynb) |
| 16.5 | [Optimization](tutorials/tu16o5_Optimization.ipynb) | [solutions](tutorials/tu16o5_Optimization_S.ipynb) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/psychdatascience/FDS-CourseTwo/blob/main/tutorials/tu16o5_Optimization.ipynb) |
| 17 | [Linear regression](tutorials/tu17_LinearRegression.ipynb) | [solutions](tutorials/tu17_LinearRegression_S.ipynb) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/psychdatascience/FDS-CourseTwo/blob/main/tutorials/tu17_LinearRegression.ipynb) |
| 18 | [Linear regression II](tutorials/tu18_LinearRegressionII.ipynb) | [solutions](tutorials/tu18_LinearRegressionII_S.ipynb) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/psychdatascience/FDS-CourseTwo/blob/main/tutorials/tu18_LinearRegressionII.ipynb) |
| 19 | [Machine learning: training and test sets, linear predictors, nearest neighbours](tutorials/tu19_MachineLearning.ipynb) | [solutions](tutorials/tu19_MachineLearning_S.ipynb) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/psychdatascience/FDS-CourseTwo/blob/main/tutorials/tu19_MachineLearning.ipynb) |
| 20 | [Machine learning II: SVMs, PCA, naive Bayes](tutorials/tu20_MachineLearningII.ipynb) | [solutions](tutorials/tu20_MachineLearningII_S.ipynb) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/psychdatascience/FDS-CourseTwo/blob/main/tutorials/tu20_MachineLearningII.ipynb) |
| 21 | [Time series](tutorials/tu21_TimeSeries.ipynb) | [solutions](tutorials/tu21_TimeSeries_S.ipynb) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/psychdatascience/FDS-CourseTwo/blob/main/tutorials/tu21_TimeSeries.ipynb) |
| 22 | [Time series II](tutorials/tu22_TimeSeriesII.ipynb) | [solutions](tutorials/tu22_TimeSeriesII_S.ipynb) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/psychdatascience/FDS-CourseTwo/blob/main/tutorials/tu22_TimeSeriesII.ipynb) |

### Databases

| # | tutorial | solutions | run online |
|---|---|---|---|
| 24 | [SQL I: databases and queries](tutorials/tu24_SQL.md) |  |  |
| 25 | [SQL II: SQLiteStudio, advanced queries](tutorials/tu25_SQLII_InClass.md) | [solutions](tutorials/tu25_SQLII_InClass_S.md) |  |
| 26 | [SQL III: SQLite from Python](tutorials/tu26_SQLFromPython.ipynb) |  | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/psychdatascience/FDS-CourseTwo/blob/main/tutorials/tu26_SQLFromPython.ipynb) |

### Artificial intelligence

| # | tutorial | solutions | run online |
|---|---|---|---|
| 23 | [Talking to machines: large language models through the API](tutorials/tu23_TalkingToMachines.ipynb) |  | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/psychdatascience/FDS-CourseTwo/blob/main/tutorials/tu23_TalkingToMachines.ipynb) |
| 23 | [Introduction to large language models and AI](tutorials/tu23_LanguageModelsIntro.ipynb) |  | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/psychdatascience/FDS-CourseTwo/blob/main/tutorials/tu23_LanguageModelsIntro.ipynb) |
| 27 | [Data from AI](tutorials/tu27_DataFromAI.ipynb) | [solutions](tutorials/tu27_DataFromAI_S.ipynb) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/psychdatascience/FDS-CourseTwo/blob/main/tutorials/tu27_DataFromAI.ipynb) |

Both need an OpenAI API key; Tutorial 23 explains how to get one.

### Neural networks from scratch

Seven tutorials that build every major kind of neural network **with nothing but NumPy**, so that no step is hidden. Every section opens with an introduction, an analogy and a note on its history (much of which comes from psychology), and every tutorial ends with the whole network written in a handful of lines. They are meant to be done in order: each reuses ideas from the ones before, and the last shows how an image generator is assembled from the networks of Tutorials 29, 30 and 32.

| # | tutorial | solutions | run online | the idea in one picture |
|---|---|---|---|---|
| 28 | [Multilayer perceptron](tutorials/tu28_NeuralNetworks_PaperSheet.ipynb) | [solutions](tutorials/tu28_NeuralNetworks_PaperSheet_S.ipynb) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/psychdatascience/FDS-CourseTwo/blob/main/tutorials/tu28_NeuralNetworks_PaperSheet.ipynb) | each neuron folds a sheet of paper until it hugs the data |
| 29 | [Convolutional networks](tutorials/tu29_ConvolutionalNeuralNetworks.ipynb) | [solutions](tutorials/tu29_ConvolutionalNeuralNetworks_S.ipynb) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/psychdatascience/FDS-CourseTwo/blob/main/tutorials/tu29_ConvolutionalNeuralNetworks.ipynb) | small stencils slide over a picture, like the edge detectors of the visual cortex |
| 30 | [Autoencoders](tutorials/tu30_Autoencoders.ipynb) | [solutions](tutorials/tu30_Autoencoders_S.ipynb) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/psychdatascience/FDS-CourseTwo/blob/main/tutorials/tu30_Autoencoders.ipynb) | describing a drawing over the phone with only two numbers |
| 31 | [Recurrent networks](tutorials/tu31_RecurrentNeuralNetworks.ipynb) | [solutions](tutorials/tu31_RecurrentNeuralNetworks_S.ipynb) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/psychdatascience/FDS-CourseTwo/blob/main/tutorials/tu31_RecurrentNeuralNetworks.ipynb) | reading with a working memory; finding words in a stream of letters |
| 32 | [Attention and transformers](tutorials/tu32_Transformers.ipynb) | [solutions](tutorials/tu32_Transformers_S.ipynb) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/psychdatascience/FDS-CourseTwo/blob/main/tutorials/tu32_Transformers.ipynb) | a cocktail party where every word listens to the others |
| 33 | [Reinforcement learning](tutorials/tu33_ReinforcementLearning.ipynb) | [solutions](tutorials/tu33_ReinforcementLearning_S.ipynb) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/psychdatascience/FDS-CourseTwo/blob/main/tutorials/tu33_ReinforcementLearning.ipynb) | learning from rewards, from a rat in a maze to dopamine neurons |
| 34 | [Diffusion models](tutorials/tu34_DiffusionModels.ipynb) | [solutions](tutorials/tu34_DiffusionModels_S.ipynb) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/psychdatascience/FDS-CourseTwo/blob/main/tutorials/tu34_DiffusionModels.ipynb) | a drop of ink in water, played backwards |

---

## Projects

Students work in groups of two or three on a project of their choice: analysing a public dataset or simulating a phenomenon. See the [project guidelines](projects/ProjectGuidelines.md) (groups, project types, finding data) and the [deliverables guidelines](projects/ProjectDeliverables.md) (how to structure the write-up and presentation).

## Also in this repository

| folder or file | contents |
|---|---|
| [`tutorials/data/`](tutorials/data) | datasets used in the tutorials (Titanic, bicycle counts, cancer data, SQLite databases, ...) |
| [`tutorials/images/`](tutorials/images) | figures used in the tutorials |
| [`StudentCodeTesting/`](StudentCodeTesting) | small example scripts for testing code |
| [`Other/`](Other) | additional material |
| [`unused/`](unused) | drafts, scratch files and copies no longer used in the course, kept for reference |
| [`TutorialList.md`](TutorialList.md) | the complete list of tutorials and topic notes |
| [`projects/`](projects) | final project guidelines and deliverables |
| [`course-notes/`](course-notes) | the instructors' planning notes for the course |

## Found a mistake?

Open an [issue](https://github.com/psychdatascience/FDS-CourseTwo/issues), or fix it yourself with a pull request: fork the repository, make the change on a branch and open a pull request, exactly as practised in Tutorials 2 and 3.

## License

The course material is released under the [MIT License](LICENSE) by Psychological Data Science.
