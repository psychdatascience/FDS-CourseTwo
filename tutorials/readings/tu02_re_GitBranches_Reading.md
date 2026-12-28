# Background reading: Jupyter notebooks, Git branches and pull requests

*Reading for Tutorial 02: Jupyter notebooks, Git branches and pull requests. Optional: this reading is not required, but it will help you understand the material and prepare for the in-class exercise.*

Tutorial 02 brings together two tools that you will use in every class this semester. **Jupyter notebooks** are where you write and run your Python, explain what you are doing and see your results. **Git branches and pull requests** are how a team works on the same project without stepping on each other's toes. This reading tells the story behind both, and ends with tips for the in-class exercise, including the pair work.

## Part 1: Jupyter notebooks

### An idea older than you might think

In 1984 the computer scientist Donald Knuth proposed what he called **literate programming**: the idea that a program should be written mainly for *people* to read, as an essay that explains its reasoning, with the code woven into the explanation. Scientific software such as Mathematica and Maple later offered "notebooks" in which text, calculations and plots lived together in one document. Jupyter notebooks belong to this family. A notebook mixes explanation (in **markdown cells**), code (in **code cells**) and the output of that code (numbers, tables and figures), so a reader can follow your thinking from the question to the answer.

### From IPython to Jupyter

The story of Jupyter starts with **IPython** ("interactive Python"). In 2001, Fernando Pérez, then a graduate student in physics, wanted a more comfortable way to explore data with Python at the command line, so he built an improved interactive shell. IPython added conveniences that you still use today: numbered inputs and outputs, tab completion, easy access to help with `?`, and "magic" commands that start with `%`, such as `%whos`.

In 2011 the IPython team released the **IPython Notebook**, which ran in a web browser and saved your code, text and results together in a single file. The notebook quickly became popular in science and teaching. Because the same notebook interface could just as easily run other programming languages, in 2014 the language-independent parts were split off into a new project named **Jupyter**, a name that nods to three of its first languages: **Ju**lia, **Py**thon and **R**. In 2017 Project Jupyter received the ACM Software System Award, one of the most prestigious awards for software. Today there are two main interfaces: the classic **Jupyter Notebook** and the newer **JupyterLab**, which adds a file browser and tabs. Either is fine for this course.

### How a notebook works

When you run `jupyter notebook` or `jupyter lab` in the terminal, two things start:

- A small **server** on your own computer. Your web browser talks to it at an address beginning with `localhost`, which means "this computer". Even though it looks like a website, nothing is sent over the internet.
- A **kernel**, a separate running Python program that actually executes your code and remembers your variables. When you run a cell, the browser sends its code to the kernel, and the kernel sends back the result.

Because one kernel runs all the cells, every cell sees the variables made by cells that were run before it. What counts is the order in which cells were *run*, shown by the numbers in square brackets (`[1]`, `[2]`, ...), not their order on the page. Restarting the kernel and running all cells from the top is the best way to check that a notebook really works.

A notebook file ends in `.ipynb` (for "IPython notebook"). Inside, it is plain text written in **JSON**, a common format for structured data. It stores each cell's type, its source text and, for code cells, its outputs. Markdown, the language of markdown cells, was created in 2004 by John Gruber, with help from Aaron Swartz, as a way to write formatted text that is still easy to read as plain text.

### Why notebooks matter in research

Notebooks have become a standard tool for exploratory analysis in psychology and neuroscience because they keep the code, the figures and the reasoning in one place. Many papers now share notebooks so that readers can rerun an analysis. The flip side is that a notebook run out of order can show results that its code no longer produces, so the habit of restarting and running everything before you share it is important.

## Part 2: Branches and pull requests

### Branches: a cheap parallel workspace

In Git, a **branch** is simply a name that points to a line of commits. Every repository starts with one branch, usually called `main` (older repositories often call it `master`; GitHub changed the default name for new repositories to `main` in 2020). When you create a new branch and commit on it, `main` does not change. When the work is finished and checked, you **merge** the branch back into `main`.

In older version control systems, branches were slow and awkward to use, so people avoided them. One of Git's design goals was to make branching and merging fast and easy. Creating a branch in Git takes a fraction of a second, so developers make them all the time: one per new feature, bug fix or experiment.

When Git merges two branches, there are two common situations:

- **Fast-forward:** if `main` has not changed since you made your branch, Git can simply move `main` forward to the end of your branch.
- **Merge commit:** if both branches have new commits, Git combines them and records a new commit with two parents. If both branches changed the *same lines* of the same file, Git cannot decide which version to keep and reports a **merge conflict**, which a person has to resolve.

### Pull requests: proposing a change

Git itself has a command called `git request-pull`, which prepares a message asking a project's maintainer to "pull" your changes; it comes from the email-based way the Linux project has long collaborated. GitHub turned this idea into a web page: a **pull request** (PR) is a request to merge one branch into another, with a place to see every change, discuss it and approve it. Reviewing someone's changes before they are merged is called **code review**, and it is one of the best ways teams catch mistakes and share knowledge.

For research, this workflow is valuable. In a lab where several people work on the same analysis, a rule that changes reach `main` only through a reviewed pull request means a half-finished change never breaks everyone else's work, and every change comes with a record of who proposed it, who checked it and why it was made.

## More examples to try

**Example 1: branches on your own computer.** This makes a practice repository with no connection to GitHub, so you can watch branches work safely. Run it in the terminal from a folder where you are happy to create a practice folder (not inside another repository).

```bash
mkdir branch-practice
cd branch-practice
git init -b main            # start a repository whose first branch is main
git config user.name "Practice Person"
git config user.email "practice@example.com"
echo "Study: memory for faces" > plan.md
git add plan.md
git commit -m "Start the study plan"
# create a branch and switch to it
git switch -c add-hypothesis
echo "Hypothesis: familiar faces are recalled faster" >> plan.md
git commit -a -m "Add a hypothesis"
git log --oneline --all     # both branches and their commits
git switch main
cat plan.md                 # no hypothesis here: main is untouched
git merge add-hypothesis    # a fast-forward merge
cat plan.md                 # now main has the hypothesis too
git branch -d add-hypothesis
git branch                  # only main is left
```

Watch the file change when you switch branches: Git really does swap the contents of your folder to match the branch you are on.

**Example 2: a notebook is just structured text.** This Python code (run it in a notebook cell) builds a tiny notebook from scratch, saves it, and reads it back, which shows what Jupyter stores inside an `.ipynb` file.

```python
import json

tiny_notebook = {
    "nbformat": 4,
    "nbformat_minor": 5,
    "metadata": {},
    "cells": [
        {"cell_type": "markdown", "id": "intro", "metadata": {},
         "source": "# Reaction times\nA tiny example notebook."},
        {"cell_type": "code", "id": "calc", "metadata": {},
         "execution_count": None, "outputs": [],
         "source": "rts = [512, 498, 530]\nsum(rts) / len(rts)"},
    ],
}

with open("tiny_example.ipynb", "w") as f:
    json.dump(tiny_notebook, f, indent=1)

with open("tiny_example.ipynb") as f:
    loaded = json.load(f)

for cell in loaded["cells"]:
    print(cell["cell_type"], "->", cell["source"].splitlines()[0])
```

The output lists each cell's type and its first line. If you open `tiny_example.ipynb` from the Jupyter file browser, it appears as a real notebook with one markdown cell and one code cell. This is also why notebooks can be tracked with Git: they are text files, although every run changes the stored outputs and execution counts, so their history is noisier than a plain `.py` file's.

**Example 3: a little IPython magic.** In a notebook code cell, try:

```python
participants = ["P01", "P02", "P03"]
n_trials = 120
%whos
```

`%whos` is an IPython "magic" command (it works in Jupyter, not in plain Python) that lists every variable you have made, with its type and value. It is a quick way to see what the kernel currently remembers.

## Getting ready for the in-class exercise

The in-class exercise for Tutorial 02 has two parts. In the first, on your own, you switch on the course environment, update the course material, start Jupyter from the terminal, make a small notebook that checks your libraries, and stop Jupyter again. In the second, with a partner, you propose a change to your partner's repository with a pull request, and review and merge theirs. As in exercise 01, you take a screenshot after each step and hand in one PDF. Here is what helps.

**Before class, make sure the basics work.** Finish Part 2 of the tutorial, so that your repository with `myFirstBranchNotebook.ipynb` is on GitHub, and check that you can `git push` from your computer. Most lost time in class comes from set-up steps.

**Every new terminal starts outside the environment.** Type `conda activate fds2` first, and look for `(fds2)` at the start of the prompt. If you start Jupyter without it, Jupyter may come from a different Python that does not have the course's libraries, and an `import` fails even though "it worked yesterday".

**Keep a shared folder up to date with `git pull`.** When someone else changes a repository you cloned (for example, a teammate fixes a script), `git pull` brings their commits into your copy. Run it from inside the repository folder, and run `git status` first: if you have changed files yourself, Git may refuse to pull until you commit them.

**Jupyter is a server you start and stop.** `jupyter lab` starts a small program, the **Jupyter server**, that keeps running in the terminal and shows its pages in your browser at an address starting with `http://localhost:8888`. Jupyter can only see files inside the folder you started it from (and folders below it), so `cd` to the right place first. To stop it, close the browser tab, then press `control-C` in the terminal (on a Mac too, not `command-C`), and answer `y` if asked. Until you do, that terminal is busy: use a second terminal window for Git, or stop Jupyter first.

**Checking which versions you have.** Every well-behaved Python library stores its version in `__version__`. A quick check in a notebook cell, here for a library that is not part of the exercise:

```python
import sys
import scipy

print("Python", sys.version.split()[0])
print("scipy", scipy.__version__)
```

If a library is missing, the `import` line fails with `ModuleNotFoundError`, which almost always means that the environment is not active, or that the library is not in it.

**Giving someone access to your repository.** Only people you add as **collaborators** (on GitHub, **Settings → Collaborators**) can push branches to your repository. GitHub sends them an invitation, and their pushes fail with `Permission denied` or `403` until they accept it. Inviting a collaborator does not let them change `main` behind your back in a team that uses pull requests: the habit, and on bigger projects a GitHub rule, is that everything goes through a reviewed pull request.

**Working on someone else's repository.** Clone it from a general folder (not inside your own repository: check with `pwd`), make a branch named after you or after the change, and push that branch with `git push --set-upstream origin <branch-name>`. Then the pull request is opened on *their* repository, from your branch into their `main`. Because you are only adding cells, and nobody else is editing the same cells, there is nothing to conflict.

**Review kindly and clearly.** When you review a pull request, open the **Files changed** tab, say thank you, mention something specific you liked, and ask questions rather than give orders ("Could you add a sentence about...?"). Good code review is friendly, specific and about the work, not the person. After you merge on GitHub, your own computer only learns about the merge when you `git switch main` and `git pull`; `git log --oneline -3` then shows the merge at the top.

**Common mistakes to watch for:** starting Jupyter without `conda activate fds2`; trying to type Git commands in the terminal where Jupyter is running; committing on `main` by accident (check the first line of `git status`); forgetting `--set-upstream` on the first push of a branch; pushing before the collaborator invitation is accepted; and forgetting to pull after a merge.

## Key ideas

- Jupyter grew out of IPython (2001) and the IPython Notebook (2011); the name Jupyter (2014) refers to Julia, Python and R.
- A notebook is a JSON text file of cells; a kernel runs the code, and the order in which cells were run is what counts.
- A Git branch is a cheap, movable name for a line of commits; merging brings the work back together.
- A pull request asks for a branch to be merged and gives the team a place to review the change first.
- Restart and run all before sharing a notebook; pull after merging on GitHub.

## Further reading

- Project Jupyter: <https://jupyter.org>
- Jupyter Notebook documentation: <https://jupyter-notebook.readthedocs.io>
- IPython documentation: <https://ipython.readthedocs.io>
- Pro Git, chapter 3 on branching: <https://git-scm.com/book/en/v2/Git-Branching-Branches-in-a-Nutshell>
- GitHub's documentation on pull requests: <https://docs.github.com/en/pull-requests>
- Markdown, by its creator: <https://daringfireball.net/projects/markdown/>
- The course reference sheets: [branch commands](../reference/GitBranchCommands.md) and [the full Jupyter review](../reference/JupyterNotebooks_FullReview.ipynb)
