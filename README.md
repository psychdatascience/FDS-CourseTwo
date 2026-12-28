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
- analyse time series (and, as optional self-study, query databases with SQL);
- use large language models from Python;
- explain, and write from scratch, the neural networks behind modern AI.

## Course map

```mermaid
flowchart LR
    A[Tools<br/>terminal, Git, Jupyter<br/>Tutorials 1-2] --> B[Python review<br/>NumPy<br/>Tutorials 3-4]
    B --> C[Visualisation<br/>matplotlib, seaborn<br/>Tutorials 4-6]
    B --> D[Working with data<br/>pandas, wrangling<br/>Tutorials 6-8]
    C --> E[Models<br/>simulation, regression<br/>Tutorials 9-11]
    D --> E
    E --> F[Machine learning<br/>Tutorials 12-13]
    E --> G[Time series<br/>Tutorial 15]
    D -.-> H[Databases, optional<br/>SQL self-study<br/>Tutorials 23-25]
    F --> I[AI<br/>language models<br/>Tutorial 14]
    F --> J[Neural networks<br/>from scratch<br/>Tutorials 16-22]
    G --> J
```

---

## Getting started

Work in Jupyter (Notebook or JupyterLab) running in your web browser, on a local copy of the files saved on your computer. IDEs and code editors (such as VS Code, PyCharm, Spyder or Cursor) and online notebook services (such as Google Colab) are not allowed.

1. **Get the material.** Clone the repository (Tutorials 1 and 2 show how), or use **Code → Download ZIP** on GitHub:
   ```bash
   git clone https://github.com/psychdatascience/FDS-CourseTwo.git
   cd FDS-CourseTwo
   ```
2. **Install conda.** Install [Anaconda](https://www.anaconda.com/download) (or the smaller Miniconda), which provides the `conda` command.
3. **Create the course environment** from the `FDS-CourseTwo` folder. It installs Python 3.12 and every library the tutorials use, in versions that work together (in-class exercise 01 walks you through it):
   ```bash
   conda env create -f environment.yml
   conda activate fds2
   ```
   Type `conda activate fds2` each time before you start Jupyter. A few optional parts of Tutorials 16–22 also use PyTorch, which you can add with `conda install -n fds2 -c conda-forge pytorch`. Tutorial 14 needs an OpenAI API key.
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
| `tuNN_Topic_PreClass.ipynb` | the **pre-class tutorial**, worked through before class (due 11:59 pm the evening before class) |
| `tuNN_Topic_InClass.ipynb` | the **in-class exercise** that goes with it, done in class (due at the end of class, 11:59 pm the same day at the latest) |
| `reference/` | reference sheets used by several tutorials (Git commands, Git glossary, branch commands, the full Jupyter review) |
| `tuNN_re_...` | a **review** of material from the first course |
| `.md` / `.pdf` | tutorials done in the terminal or in a database tool rather than in Python |

Solutions are kept privately by the teaching team, so the solutions column below is left empty.

---

## The tutorials

The complete list, with topic notes, is in [TutorialList.md](TutorialList.md).

### Tools of the trade

| # | tutorial | solutions |
|---|---|---|
| 1 | [The terminal, Git and GitHub: a warm-up](tutorials/tu01_re_GitGitHub_PreClass.md) |  |
| 2 | [Jupyter notebooks, Git branches and pull requests](tutorials/tu02_re_GitBranches_PreClass.md) · optional: [the full Jupyter review](tutorials/reference/JupyterNotebooks_FullReview.ipynb) |  |

Reference sheets: [Git commands](tutorials/reference/GitCommands.md), [Git glossary](tutorials/reference/GitGlossary.md), [branch commands](tutorials/reference/GitBranchCommands.md).

### Python review

| # | tutorial | solutions |
|---|---|---|
| 3 | [Python review: objects, types, ifs, loops and functions](tutorials/tu03_re_PythonVariables_PreClass.ipynb) |  |
| 4 | [NumPy and Matplotlib review: arrays, and plotting them](tutorials/tu04_re_Numpy_PreClass.ipynb) |  |

### Visualisation

| # | tutorial | solutions |
|---|---|---|
| 5 | [Multi-panel figures: subplot, subplots and subplot_mosaic](tutorials/tu05_MultiPanelFigures_PreClass.ipynb) |  |

### Working with data

| # | tutorial | solutions |
|---|---|---|
| 6 | [Pandas and Seaborn review: tables, and plotting them](tutorials/tu06_re_Pandas_PreClass.ipynb) |  |
| 7 | [Data wrangling](tutorials/tu07_DataWrangling_PreClass.ipynb) |  |
| 8 | [Data wrangling II: groups, duplicates and transformations](tutorials/tu08_DataWranglingII_PreClass.ipynb) |  |

### Models, simulation and machine learning

| # | tutorial | solutions |
|---|---|---|
| 9 | [Simulations](tutorials/tu09_Simulations_PreClass.ipynb) |  |
| 10 | [Optimization and linear regression](tutorials/tu10_Optimization_PreClass.ipynb) |  |
| 11 | [Linear regression II](tutorials/tu11_LinearRegressionII_PreClass.ipynb) |  |
| 12 | [Machine learning: training and test sets, linear predictors, nearest neighbours](tutorials/tu12_MachineLearning_PreClass.ipynb) |  |
| 13 | [Machine learning II: SVMs, PCA, naive Bayes](tutorials/tu13_MachineLearningII_PreClass.ipynb) |  |
| 15 | [Time series: dates, times and real data over time](tutorials/tu15_TimeSeries_PreClass.ipynb) |  |

### Artificial intelligence

| # | tutorial | solutions |
|---|---|---|
| 14 | [AI with Python: language models, prompts and data](tutorials/tu14_LanguageModelsIntro_PreClass.ipynb) |  |

It needs an OpenAI API key; the tutorial explains how to get one.

### Neural networks from scratch

Seven tutorials that build every major kind of neural network **with nothing but NumPy**, so that no step is hidden. Every section opens with an introduction, an analogy and a note on its history (much of which comes from psychology), and every tutorial ends with the whole network written in a handful of lines. They are meant to be done in order: each reuses ideas from the ones before, and the last shows how an image generator is assembled from the networks of Tutorials 17, 18 and 20.

| # | tutorial | solutions | the idea in one picture |
|---|---|---|---|
| 16 | [Multilayer perceptron](tutorials/tu16_NeuralNetworks_PaperSheet_PreClass.ipynb) |  | each neuron folds a sheet of paper until it hugs the data |
| 17 | [Convolutional networks](tutorials/tu17_ConvolutionalNeuralNetworks_PreClass.ipynb) |  | small stencils slide over a picture, like the edge detectors of the visual cortex |
| 18 | [Autoencoders](tutorials/tu18_Autoencoders_PreClass.ipynb) |  | describing a drawing over the phone with only two numbers |
| 19 | [Recurrent networks](tutorials/tu19_RecurrentNeuralNetworks_PreClass.ipynb) |  | reading with a working memory; finding words in a stream of letters |
| 20 | [Attention and transformers](tutorials/tu20_Transformers_PreClass.ipynb) |  | a cocktail party where every word listens to the others |
| 21 | [Reinforcement learning](tutorials/tu21_ReinforcementLearning_PreClass.ipynb) |  | learning from rewards, from a rat in a maze to dopamine neurons |
| 22 | [Diffusion models](tutorials/tu22_DiffusionModels_PreClass.ipynb) (optional self-study, not covered in class) |  | a drop of ink in water, played backwards |

### Databases (optional self-study)

These three tutorials are not covered in class this semester, and nothing in the course depends on them. They are here for anyone who wants to learn SQL, the language most research databases and many data services use: work through them at your own pace, in order, and ask in class or office hours if you get stuck.

| # | tutorial | solutions |
|---|---|---|
| 23 | [SQL I: databases and queries](tutorials/tu23_SQL_PreClass.md) |  |
| 24 | [SQL II: SQLiteStudio, advanced queries](tutorials/tu24_SQLII_PreClass.md) |  |
| 25 | [SQL III: SQLite from Python](tutorials/tu25_SQLFromPython_PreClass.ipynb) |  |

---

## Projects

Students do two group projects, in groups of two or three: analysing a public dataset or simulating a phenomenon. Each starts with an approved proposal written with the [proposal template](projects/ProjectProposalTemplate.docx), and ends with an APA-style report of at most 10 pages, the GitHub repository and the PowerPoint slides of a 10-minute presentation. See the [project guidelines](projects/ProjectGuidelines.md) (groups, project types, finding data) and the [deliverables guidelines](projects/ProjectDeliverables.md) (how to structure the write-up and presentation).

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

Open an [issue](https://github.com/psychdatascience/FDS-CourseTwo/issues), or fix it yourself with a pull request: fork the repository, make the change on a branch and open a pull request, exactly as practised in Tutorials 1 and 2.

## License

The course material is released under the [MIT License](LICENSE) by Psychological Data Science.
