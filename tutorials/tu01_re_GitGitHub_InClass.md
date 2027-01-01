# In-class exercise 01: your setup and the terminal

> **Rules for this tutorial and its exercise.**
>
> - **No AI tools.** Please do not use ChatGPT, Claude, Gemini, GitHub Copilot, or AI features built into an editor, notebook or browser to write, fix or explain your code or your answers.
> - **Only the tools this tutorial asks for.** Use the terminal (and, where the tutorial says so, GitHub or Jupyter in your web browser). IDEs and code editors (such as VS Code, PyCharm, Spyder or Cursor) are not allowed.
> - **Nothing else open.** Keep only this tutorial and the tools it asks you to use open on your computer, and please close all other windows and browser tabs.
>
> Working through these problems yourself is how the skills stick, and the instructor and TAs are always glad to help, in class and in office hours.

This short exercise checks that your computer is ready for the semester and that you can find your way around from the terminal. It takes about 30 to 40 minutes, most of it waiting for the course environment to install. You will take a **screenshot after each step** and hand in all the screenshots as **one PDF on Canvas**.

**Due:** at the end of class (11:59 pm the same day at the latest).

### What you need

- The terminal: **Terminal** on Mac, any terminal on Linux. **Windows: use Git Bash** (installed with Git for Windows). The Anaconda Prompt and PowerShell do not understand several of the commands below (such as `mkdir -p` and `ls *.csv`), so please do every step in Git Bash.
- Anaconda (or Miniconda), Git and your GitHub account, set up as in the [pre-class tutorial](tu01_re_GitGitHub_PreClass.md), and the repository you made there. You will create the course's Python environment in this exercise.
- Two files from the **Start here** module on Canvas: `environment.yml` and the datasets zip (`data_2027.zip`).

### How to take a screenshot

- **Mac:** press `command-shift-4`, then drag over the terminal window (or press the space bar and click the window). The picture is saved on your Desktop.
- **Windows:** press `Windows-shift-S`, select the window, then paste the picture into your document.
- **Linux:** press `Print Screen` or use your desktop's screenshot tool.

Make sure each screenshot shows the **commands you typed and what the terminal printed**.

---

### Step 1: Where am I?

Open the terminal and type:

```bash
pwd
ls
```

`pwd` prints the folder you are in (your home folder), and `ls` lists what is in it. **Screenshot 1.**

### Before Step 2: connect conda to your terminal (once per computer)

Your terminal needs to know where conda lives before `conda --version` (Step 2) and `conda activate` (Step 5) can work. You do this once per computer, and then never again.

- **Windows:** open the **Anaconda Prompt** from the Start menu, type `conda init bash` and press return. Close the Anaconda Prompt, then **close Git Bash and open it again**, and go back to your course work in Git Bash.
- **Mac:** the Anaconda installer usually does this for you. If Step 2 says `conda: command not found`, or Step 5 says that you should run `conda init`, type `~/anaconda3/bin/conda init zsh` (if Anaconda or Miniconda is in another folder, such as `/opt/anaconda3` or `~/miniconda3`, use that folder instead), then **close Terminal and open it again**. The Mac terminal uses a shell called zsh, which is why the command ends in `zsh`.
- **Linux:** if `conda` is not found, run `~/anaconda3/bin/conda init bash` (or `~/miniconda3/bin/conda init bash`), then close and reopen the terminal.

No screenshot for this step. If it does not work, ask the instructor or a TA: it is a two-minute fix together.

### Step 2: Are Git and conda installed?

```bash
git --version
conda --version
```

Each command should print a version number. If one prints "command not found", ask the instructor or a TA now: we will fix it together. **Screenshot 2.**

### Step 3: Make a folder for the course

```bash
cd ~/Documents
mkdir -p FDS2
cd FDS2
pwd
```

You now have a folder `FDS2` inside `Documents`, and `pwd` shows that you are in it. **Screenshot 3.**

### Step 4: Get the course files from Canvas

Everything for this course comes from Canvas. In the **Start here** module, download `environment.yml` and the datasets zip, `data_2027.zip`, and move both into your new `FDS2` folder (they usually land in `Downloads`; drag them into `Documents/FDS2`). Then unzip the datasets there:

```bash
unzip data_2027.zip
ls
```

(If `unzip` is not found, double-click the zip in your file browser instead, and make sure the `data` folder ends up inside `FDS2`.) `ls` shows the folder `data`, the file `environment.yml` and the zip. **Screenshot 4.**

From now on, save every notebook you download from Canvas into this `FDS2` folder: the notebooks read their datasets from the `data` folder next to them.

### Step 5: Create the course's Python environment

An **environment** is a separate, self-contained Python installation with exactly the libraries this course needs, in versions that work together. Everyone in the class uses the same one, called `fds2`, so code that works for one of us works for all of us. The recipe is in `environment.yml`. Create the environment from it (this downloads the libraries and takes about 5 to 10 minutes, so start it right away), then switch it on and check it:

```bash
conda env create -f environment.yml
conda activate fds2
python --version
jupyter --version
```

`python --version` should print Python 3.12, and the start of your terminal prompt should now show `(fds2)`. **Screenshot 5.**

From now on, **every time** you open a terminal to work on this course, type `conda activate fds2` before starting Jupyter. (If the course's `environment.yml` changes during the semester, update your environment with `conda env update -f environment.yml --prune`.)

### Step 6: Look around

```bash
ls
cd data
ls
ls *.csv
cd ..
pwd
```

The first `ls` shows what is in `FDS2`. `cd data` moves into the datasets folder, where `ls` lists every dataset and `ls *.csv` only the `.csv` files (the `*` matches anything). `cd ..` moves you up one folder, back to `FDS2`, as `pwd` shows. **Screenshot 6.**

### Step 7: Check Git

Go to the repository you made in the pre-class tutorial (use your own folder and repository name, for example `cd ~/Documents/GitHub/inClassRep`), then:

```bash
git status
git log --oneline -3
```

`git status` should say that you are on branch `main` and that your branch is up to date with `origin/main`, and `git log` shows your three most recent commits. **Screenshot 7.**

---

## What to turn in

Put your seven screenshots, in order, into one document (Word, Pages or Google Docs all work), write the step number above each one, and save or export it as a **PDF**. Upload the PDF to the **In-class exercise 01** assignment on Canvas.
