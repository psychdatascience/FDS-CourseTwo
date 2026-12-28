# In-class exercise 01: your setup and the terminal

> **Rules for this tutorial and its exercise.**
>
> - **No AI tools.** Please do not use ChatGPT, Claude, Gemini, GitHub Copilot, or AI features built into an editor, notebook or browser to write, fix or explain your code or your answers.
> - **Only the tools this tutorial asks for.** Use the terminal (and, where the tutorial says so, GitHub or Jupyter in your web browser). IDEs and code editors (such as VS Code, PyCharm, Spyder or Cursor) are not allowed.
> - **Nothing else open.** Keep only this tutorial and the tools it asks you to use open on your computer, and please close all other windows and browser tabs.
>
> Working through these problems yourself is how the skills stick, and the instructor and TAs are always glad to help, in class and in office hours.

This short exercise checks that your computer is ready for the semester and that you can find your way around from the terminal. It takes about 20 to 30 minutes. You will take a **screenshot after each step** and hand in all the screenshots as **one PDF on Canvas**.

**Due:** at the end of class (11:59 pm the same day at the latest).

### What you need

- The terminal: **Terminal** on Mac, **Git Bash** or the **Anaconda Prompt** on Windows, any terminal on Linux.
- Anaconda (Python and Jupyter), Git and your GitHub account, set up as in the [pre-class tutorial](tu01_re_GitGitHub_PreClass.md).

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

### Step 2: Are the tools installed?

```bash
git --version
python --version
conda --version
jupyter --version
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

### Step 4: Get the course tutorials

Clone the course repository, **naming this semester's branch** (`2027/spring`), and move into its `tutorials` folder:

```bash
git clone --branch 2027/spring https://github.com/psychdatascience/FDS-CourseTwo.git
cd FDS-CourseTwo/tutorials
pwd
```

**Screenshot 4.**

### Step 5: Look around

```bash
ls
ls *_PreClass*
ls data
cd ..
ls
```

The first `ls` shows every tutorial file. `ls *_PreClass*` lists only the pre-class tutorials (the `*` matches anything), and `ls data` lists the datasets we will use. `cd ..` moves you up one folder, back to `FDS-CourseTwo`. **Screenshot 5.**

### Step 6: Check Git

```bash
git status
git log --oneline -3
```

`git status` should say that you are on branch `2027/spring` and that there is nothing to commit, and `git log` shows the three most recent changes to the course. **Screenshot 6.**

---

## What to turn in

Put your six screenshots, in order, into one document (Word, Pages or Google Docs all work), write the step number above each one, and save or export it as a **PDF**. Upload the PDF to the **In-class exercise 01** assignment on Canvas.
