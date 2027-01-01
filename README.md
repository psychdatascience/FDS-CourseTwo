# Foundations of Psychological Data Science II

> **This repository is public, but students don't use it.** It is the source of the Canvas course, for the teaching team. Students get every file (tutorials, in-class exercises, datasets and the environment file) from Canvas, where each one opens at its set time. The Canvas package is built from this repository by `tools/build_canvas.py` in `FDS-CourseTwo-syllabus`. Please don't share links to this repository with students.

The second course in data science for psychology students (**FDS-II, PSY 371F**). It starts by reviewing the tools of the first course, then covers data wrangling, reshaping, time series, simulation, inference by resampling, regression and machine learning, and ends with neural networks, AI and learning models, each used on real data. Three more kinds of neural network and an introduction to SQL are available as optional self-study.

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
    B --> D[Working with data<br/>pandas, wrangling, reshaping<br/>Tutorials 6-9]
    D --> G[Time series<br/>Tutorial 10]
    C --> E[Models and inference<br/>simulation, resampling, regression<br/>Tutorials 11-14]
    D --> E
    G --> E
    E --> F[Machine learning<br/>Tutorials 15-16]
    F --> J[Neural networks<br/>for data analysis<br/>Tutorials 17-19]
    J --> I[AI<br/>language models<br/>Tutorial 20]
    I --> L[Reinforcement learning<br/>fitting learning models to choices<br/>Tutorial 21]
    J -.-> K[Neural networks, optional<br/>autoencoders, recurrent, diffusion<br/>Tutorials 22-24]
    D -.-> H[Databases, optional<br/>SQL self-study<br/>Tutorials 25-27]
```

---

## Getting started

Work in Jupyter (Notebook or JupyterLab) running in your web browser, on a local copy of the files saved on your computer. IDEs and code editors (such as VS Code, PyCharm, Spyder or Cursor) and online notebook services (such as Google Colab) are not allowed.

1. **Get the material.** Students: download `environment.yml` and the datasets zip from Canvas's *Start here* module into a course folder, `Documents/FDS2`, and unzip the zip there (it makes `FDS2/data`). Each week, download the notebook from Canvas into the same folder. In-class exercise 01 walks through it. Teaching team: clone this repository.
2. **Install conda.** Install [Anaconda](https://www.anaconda.com/download) (or the smaller Miniconda), which provides the `conda` command.
3. **Create the course environment** from the folder that holds `environment.yml`. It installs Python 3.12 and every library the tutorials use, in versions that work together (in-class exercise 01 walks you through it):
   ```bash
   conda env create -f environment.yml
   conda activate fds2
   ```
   Type `conda activate fds2` each time before you start Jupyter. A few optional parts of Tutorials 17–24 also use PyTorch, which you can add with `conda install -n fds2 -c conda-forge pytorch`. Tutorial 20 needs an OpenAI API key.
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
| `tuNN_Topic_InClass.ipynb` | the **in-class exercise** that goes with it, done in class (due at the end of class; late until 11:59 pm that day for 30% off) |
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
| 7 | [Data wrangling I: cleaning a real data set](tutorials/tu07_DataWrangling_PreClass.ipynb) |  |
| 8 | [Data wrangling II: groups, duplicates and transformations](tutorials/tu08_DataWranglingII_PreClass.ipynb) |  |

### Reshaping data and time series

| # | tutorial | solutions |
|---|---|---|
| 9 | [Reshaping and combining data: merge, melt, pivot and groupby](tutorials/tu09_ReshapingData_PreClass.ipynb) |  |
| 10 | [Time series: dates, times and real data over time](tutorials/tu10_TimeSeries_PreClass.ipynb) |  |

### Models, inference and machine learning

| # | tutorial | solutions |
|---|---|---|
| 11 | [Simulations](tutorials/tu11_Simulations_PreClass.ipynb) |  |
| 12 | [Inference by resampling: bootstrap confidence intervals, permutation tests and effect sizes](tutorials/tu12_InferenceResampling_PreClass.ipynb) |  |
| 13 | [Optimization and linear regression](tutorials/tu13_Optimization_PreClass.ipynb) |  |
| 14 | [Linear regression II](tutorials/tu14_LinearRegressionII_PreClass.ipynb) |  |
| 15 | [Machine learning: training and test sets, linear predictors, logistic regression, nearest neighbours](tutorials/tu15_MachineLearning_PreClass.ipynb) |  |
| 16 | [Machine learning II: support vector machines, PCA and naive Bayes](tutorials/tu16_MachineLearningII_PreClass.ipynb) |  |

### Neural networks, AI and learning models

Tutorials 17–19 build the main kinds of neural network **with nothing but NumPy**, so that no step is hidden, and then use them on real data. Tutorial 20 uses a language model from Python, building on the transformers of Tutorial 19, and Tutorial 21 fits a learning model to people's choices. Every section opens with an introduction, an analogy and a note on its history (much of which comes from psychology). They are meant to be done in order: each reuses ideas from the ones before. Tutorial 20 needs an OpenAI API key; the tutorial explains how to get one.

| # | tutorial | solutions | the idea in one picture |
|---|---|---|---|
| 17 | [Multilayer perceptron](tutorials/tu17_NeuralNetworks_PaperSheet_PreClass.ipynb) |  | each neuron folds a sheet of paper until it hugs the data |
| 18 | [Convolutional networks](tutorials/tu18_ConvolutionalNeuralNetworks_PreClass.ipynb) |  | small stencils slide over a picture, like the edge detectors of the visual cortex |
| 19 | [Attention and transformers](tutorials/tu19_Transformers_PreClass.ipynb) |  | a cocktail party where every word listens to the others |
| 20 | [AI with Python: language models, prompts and data](tutorials/tu20_LanguageModelsIntro_PreClass.ipynb) |  | a very well-read autocomplete, called from your own code |
| 21 | [Reinforcement learning: fitting learning models to choices](tutorials/tu21_ReinforcementLearning_PreClass.ipynb) |  | learning from rewards, from a rat in a maze to dopamine neurons |

### Neural networks (optional self-study)

Three more networks, not covered in class, for anyone who wants to go further. The last shows how an image generator is assembled from the networks of Tutorials 18, 22 and 19.

| # | tutorial | solutions | the idea in one picture |
|---|---|---|---|
| 22 | [Autoencoders](tutorials/tu22_Autoencoders_PreClass.ipynb) |  | describing a drawing over the phone with only two numbers |
| 23 | [Recurrent networks](tutorials/tu23_RecurrentNeuralNetworks_PreClass.ipynb) |  | reading with a working memory; finding words in a stream of letters |
| 24 | [Diffusion models](tutorials/tu24_DiffusionModels_PreClass.ipynb) |  | a drop of ink in water, played backwards |

### Databases (optional self-study)

These three tutorials are not covered in class this semester, and nothing in the course depends on them. They are here for anyone who wants to learn SQL, the language most research databases and many data services use: work through them at your own pace, in order, and ask in class or office hours if you get stuck.

| # | tutorial | solutions |
|---|---|---|
| 25 | [SQL I: databases and queries](tutorials/tu25_SQL_PreClass.md) |  |
| 26 | [SQL II: further SQL queries](tutorials/tu26_SQLII_PreClass.md) |  |
| 27 | [SQL III: SQLite from Python](tutorials/tu27_SQLFromPython_PreClass.ipynb) |  |

---

## Projects

Students do two group projects, in groups of two or three: analysing a dataset or simulating a phenomenon. The [example datasets](projects/datasets/README.md) folder has 10 simulated studies for each project, plus one real, public dataset for Project 1 (the age of the U.S. Congress and the people it represents), with codebooks and starter questions, and groups may also bring their own public data. Each starts with an approved proposal written with the [proposal template](projects/ProjectProposalTemplate.docx), and ends with an APA-style report of at most 10 pages, the GitHub repository and the PowerPoint slides of a 10-minute presentation. See the [project guidelines](projects/ProjectGuidelines.md) (groups, project types, finding data) and the [deliverables guidelines](projects/ProjectDeliverables.md) (how to structure the write-up and presentation).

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

Teaching team: open an issue in this repository, or fix it on a branch and open a pull request into the current semester's branch. Students: please tell us on Canvas.

## License

The course material is released under the [MIT License](LICENSE) by Psychological Data Science.
