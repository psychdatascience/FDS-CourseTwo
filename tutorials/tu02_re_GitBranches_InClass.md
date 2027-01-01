# In-class exercise 02: running Jupyter from the terminal, and pull requests in pairs

> **Rules for this tutorial and its exercise.**
>
> - **No AI tools.** Please do not use ChatGPT, Claude, Gemini, GitHub Copilot, or AI features built into an editor, notebook or browser to write, fix or explain your code or your answers.
> - **Only the tools this tutorial asks for.** Use the terminal (and, where the tutorial says so, GitHub or Jupyter in your web browser). IDEs and code editors (such as VS Code, PyCharm, Spyder or Cursor) are not allowed.
> - **Nothing else open.** Keep only this tutorial and the tools it asks you to use open on your computer, and please close all other windows and browser tabs.
>
> Working through these problems yourself is how the skills stick, and the instructor and TAs are always glad to help, in class and in office hours.

This exercise has two parts. In **Part A** (about 20 minutes, on your own) you check that you can start Jupyter from the terminal, find your course files and run a notebook. In **Part B** (about 25 minutes, with a partner) you propose a change to your partner's repository with a pull request, and review and merge theirs: the way your group will work on its project. The whole exercise takes about 45 to 50 minutes. You will take a **screenshot after each step** and hand in all the screenshots as **one PDF on Canvas**.

**Due:** at the end of class (11:59 pm the same day at the latest).

You need the `FDS2` folder (with the `data` folder in it) and the `fds2` environment from [in-class exercise 01](tu01_re_GitGitHub_InClass.md), and, for Part B, the repository with `myFirstBranchNotebook.ipynb` that you made in Part 2 of the [pre-class tutorial](tu02_re_GitBranches_PreClass.md). Use the same terminal as in exercise 01 (**Windows: use Git Bash**). Screenshots: `command-shift-4` on Mac, `Windows-shift-S` on Windows.

---

## Part A: Jupyter from the terminal (on your own)

### Step 1: Go to your course folder

```bash
conda activate fds2
cd ~/Documents/FDS2
ls
```

`conda activate fds2` switches on the course environment you created in exercise 01 (your prompt shows `(fds2)`). `ls` shows the `data` folder and `environment.yml`. **Screenshot 1.**

### Step 2: Start Jupyter from the terminal

```bash
jupyter lab
```

(`jupyter notebook` also works.) Jupyter opens in your web browser, and the terminal prints a few lines, including an address that starts with `http://localhost:8888`. Leave this terminal open: closing it stops Jupyter. **Screenshot 2: the terminal, showing the address.**

### Step 3: Find your course files in Jupyter

Jupyter's file browser (left side) shows the `FDS2` folder, where you started it. Double-click `data` to see the datasets, then double-click one `.csv` file to open it in Jupyter's table viewer. **Screenshot 3: the browser, showing the file list and the open dataset.** Click the folder icon at the top of the file list to go back to `FDS2`.

Each pre-class tutorial opens on Canvas at the end of the class before it. Download it into this `FDS2` folder, and it shows up here, ready to open.

### Step 4: Make and run a notebook

In the `FDS2` folder, create a new notebook (**File → New → Notebook**, Python 3 kernel). Rename it `setup_check.ipynb`. In the first cell, type and run (`shift-return`):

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

## Part B: pull requests in pairs (about 25 minutes)

Pair up with a classmate. You each play both roles: the **contributor**, who proposes a change to the partner's repository, and the **reviewer**, who checks and merges the partner's change into their own repository. (If there is an odd number of students, make one group of three and go round in a circle: A contributes to B's repository, B to C's, and C to A's.)

### Step 6: Give your partner access

On GitHub, open your repository from the pre-class tutorial (the one with `myFirstBranchNotebook.ipynb`), go to **Settings → Collaborators** (it may be listed under **Access** in the left sidebar), click **Add people** and add your partner by their GitHub username. Then accept your partner's invitation: it arrives by email and on GitHub's notifications page. Until you accept, you cannot push to their repository. **Screenshot 6: your Collaborators page, showing your partner.**

### Step 7: Clone your partner's repository and make a branch

Copy the address from the green **Code** button on *your partner's* repository page. Then, in the terminal, go to the folder where you keep your repositories (for example `~/Documents/GitHub` from tutorial 01; not inside another repository), clone, and make a branch named after you:

```bash
cd ~/Documents/GitHub
git clone https://github.com/partnerusername/partnerrepo.git
cd partnerrepo
git switch -c add-yourname
git branch
```

Use the real address, folder name and your own name. `git branch` should show `* add-yourname`. **Screenshot 7.**

### Step 8: Add two cells to your partner's notebook

Start Jupyter from this folder (`conda activate fds2`, then `jupyter lab`) and open your partner's `myFirstBranchNotebook.ipynb`. Add a markdown cell that introduces you, and a code cell that prints a fun fact about you (for example `print("I have been to 14 countries")`). Run both cells and save the notebook. **Screenshot 8: the notebook with your two new cells.** Then close the browser tab and stop Jupyter with `control-C` in the terminal.

### Step 9: Commit and push your branch

```bash
git status
git commit -am "Add a cell from yourname"
git push --set-upstream origin add-yourname
```

`git status` should list the notebook as `modified`. (`-am` is `-a` and `-m` together; it is enough here because the notebook is already tracked.) If the push says `Permission denied` or `403`, the invitation from Step 6 has not been accepted yet. **Screenshot 9: the output of the push.**

### Step 10: Open a pull request on your partner's repository

On GitHub, on *your partner's* repository, open a pull request from `add-yourname` into `main`, with a short title and one sentence saying what you changed and why. Copy the web address of the pull request page: you will paste it into your PDF. **Screenshot 10: your open pull request.**

### Step 11: Review and merge your partner's pull request

Open the **Pull requests** tab of *your own* repository and click your partner's pull request. Look at the **Files changed** tab. Leave a friendly comment (thank them and mention something you liked), then use **Review changes → Approve**, and merge with **Merge pull request → Confirm merge**. Click **Delete branch**. **Screenshot 11: the pull request page, showing your comment and "Merged".**

### Step 12: Bring the merge down to your computer

```bash
cd ~/Documents/GitHub/yourrepo
git switch main
git pull
git log --oneline -3
```

Use your own repository's folder name. `git pull` should report `Fast-forward`, and `git log` shows `Merge pull request` and your partner's commit at the top. **Screenshot 12.**

If GitHub ever reports a **conflict** (two changes to the same lines that Git cannot combine by itself), don't panic: ask the instructor or a TA and we will resolve it together.

---

## What to turn in

Put your twelve screenshots, in order, into one document (Word, Pages or Google Docs all work), write the step number above each one, and save or export it as a **PDF**. Under screenshot 10, also paste the web address of the pull request you opened on your partner's repository. Upload the PDF to the **In-class exercise 02** assignment on Canvas.
