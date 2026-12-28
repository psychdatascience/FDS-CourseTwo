# In-class exercise 02: running Jupyter from the terminal

> **Rules for this tutorial and its exercise.**
>
> - **No AI tools.** Please do not use ChatGPT, Claude, Gemini, GitHub Copilot, or AI features built into an editor, notebook or browser to write, fix or explain your code or your answers.
> - **Only the tools this tutorial asks for.** Use the terminal (and, where the tutorial says so, GitHub or Jupyter in your web browser). IDEs and code editors (such as VS Code, PyCharm, Spyder or Cursor) are not allowed.
> - **Nothing else open.** Keep only this tutorial and the tools it asks you to use open on your computer, and please close all other windows and browser tabs.
>
> Working through these problems yourself is how the skills stick, and the instructor and TAs are always glad to help, in class and in office hours.

This short exercise checks that you can start Jupyter from the terminal, find the course files and run a notebook. It takes about 20 to 30 minutes. You will take a **screenshot after each step** and hand in all the screenshots as **one PDF on Canvas**.

**Due:** at the end of class (11:59 pm the same day at the latest).

You need the `FDS2` folder, the course repository and the `fds2` environment from [in-class exercise 01](tu01_re_GitGitHub_InClass.md). Screenshots: `command-shift-4` on Mac, `Windows-shift-S` on Windows.

---

### Step 1: Go to your course folder and update it

```bash
conda activate fds2
cd ~/Documents/FDS2/FDS-CourseTwo
git pull
cd ..
ls
```

`conda activate fds2` switches on the course environment you created in exercise 01 (your prompt shows `(fds2)`). `git pull` brings in any changes made to the course since you cloned it. After `cd ..` you are back in `FDS2`, and `ls` shows the `FDS-CourseTwo` folder. **Screenshot 1.**

### Step 2: Start Jupyter from the terminal

```bash
jupyter lab
```

(`jupyter notebook` also works.) Jupyter opens in your web browser, and the terminal prints a few lines, including an address that starts with `http://localhost:8888`. Leave this terminal open: closing it stops Jupyter. **Screenshot 2: the terminal, showing the address.**

### Step 3: Find the tutorials in Jupyter

In Jupyter's file browser (left side), double-click `FDS-CourseTwo`, then `tutorials`. Open `tu03_re_PythonVariables_PreClass.ipynb`, the tutorial for our next class. **Screenshot 3: the browser, showing the file list and the open tutorial.**

### Step 4: Make and run a notebook

Go back to the `FDS2` folder in the file browser (click the folder icon at the top of the file list), and create a new notebook (**File → New → Notebook**, Python 3 kernel). Rename it `setup_check.ipynb`. In the first cell, type and run (`shift-return`):

```python
import sys
import numpy, pandas, matplotlib, seaborn, sklearn

print("Python", sys.version.split()[0])
for library in (numpy, pandas, matplotlib, seaborn, sklearn):
    print(library.__name__, library.__version__)
```

In a second cell, run:

```python
import matplotlib.pyplot as plt

plt.plot([1, 2, 3, 4], [1, 4, 9, 16], marker="o")
plt.title("My setup works")
plt.show()
```

Save the notebook. If an `import` fails, ask the instructor or a TA now. **Screenshot 4: both cells and their output.**

### Step 5: Stop Jupyter

Close the browser tab, go back to the terminal and press `control-C` (on Mac, too), then confirm with `y` if asked. The terminal prompt comes back. Then type:

```bash
ls
```

and check that `setup_check.ipynb` is in your `FDS2` folder. **Screenshot 5.**

---

## What to turn in

Put your five screenshots, in order, into one document (Word, Pages or Google Docs all work), write the step number above each one, and save or export it as a **PDF**. Upload the PDF to the **In-class exercise 02** assignment on Canvas.
