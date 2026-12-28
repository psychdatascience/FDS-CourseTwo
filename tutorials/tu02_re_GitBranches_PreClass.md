# Jupyter notebooks, Git branches and pull requests

**Before you start (optional):** the [background reading for this tutorial](readings/tu02_re_GitBranches_Reading.md) tells the history of the ideas and tools, adds extra code examples, and helps you prepare for the in-class exercise.

> **Rules for this tutorial and its exercise.**
>
> - **No AI tools.** Please do not use ChatGPT, Claude, Gemini, GitHub Copilot, or AI features built into an editor, notebook or browser to write, fix or explain your code or your answers.
> - **Only the tools this tutorial asks for.** Use the terminal (and, where the tutorial says so, GitHub or Jupyter in your web browser). IDEs and code editors (such as VS Code, PyCharm, Spyder or Cursor) are not allowed.
> - **Nothing else open.** Keep only this tutorial and the tools it asks you to use open on your computer, and please close all other windows and browser tabs.
>
> Working through these problems yourself is how the skills stick, and the instructor and TAs are always glad to help, in class and in office hours.

In the previous tutorial, *The terminal, Git and GitHub: a warm-up* (tu01), you practised the basic Git cycle on your own: clone, change, commit, push and pull. Today you take the step that turns Git from a personal backup tool into a way of **working together**.

This class has three parts. **Part 1** is a quick refresher on Jupyter notebooks, the home base for all our work. In **Part 2** you learn Git **branches** and **pull requests** on your own repository, and the file you add on your branch is the notebook you make in Part 1. In **Part 3** you work in pairs: you propose a change to your partner's repository with a pull request, and your partner reviews and merges it. This is exactly how your group will work on its project.

### Why this matters for a psychologist or neuroscientist

Picture a lab of four students analysing the same eye-tracking study. One is fixing how blinks are removed, another is adding a new figure, a third is rewriting the statistics. If they all edit the same files directly, sooner or later someone's half-finished change breaks the analysis that everyone else relies on, the night before a lab meeting. Branches solve this: each person works on their own copy of the project, and a change only reaches the shared, working version after a teammate has looked at it in a pull request. Many labs, open-science projects and companies work exactly this way, and so will your group this semester.

---

### Learning goals

By the end of this class you will be able to:

- Create, run and save a Jupyter notebook, and move quickly between markdown and code cells
- Understand what Git branches are for
- Create, switch, push, merge and delete branches
- Make, review and merge a pull request, including on someone else's repository

### How this tutorial is organized

| Part | What you do | Rough time |
|---|---|---|
| Part 1: Jupyter notebooks in ten minutes | Start a notebook, run code and markdown cells, learn the keyboard shortcuts | 10–15 minutes |
| Part 2: Branches and pull requests | On your own repo: make a branch, add your notebook, push, open a pull request, merge, clean up | 35 minutes |
| Part 3: Pull requests in pairs | Propose a change to a partner's repo and review theirs | 25 minutes |
| What to turn in | Two links, on Canvas | 5 minutes |

### Prerequisites

- Internet access
- Anaconda (Python and Jupyter), a Linux/Unix terminal (Terminal on Mac, Git Bash or the Anaconda Prompt on Windows), Git and a GitHub account
- The [terminal, Git and GitHub warm-up](tu01_re_GitGitHub_PreClass.md) tutorial (tu01), including being able to `git push` to GitHub from your computer
- Optional, the long version of Part 1: [the full Jupyter notebook review](reference/JupyterNotebooks_FullReview.ipynb), including how to make PDFs with `nbconvert`
- Reference sheets: [Git commands](reference/GitCommands.md), [Git glossary](reference/GitGlossary.md), [branch commands](reference/GitBranchCommands.md)

---

# Part 1: Jupyter notebooks in ten minutes

You used notebooks throughout FDS I, so this part is a quick warm-up. Its second job is practical: the notebook you make here is the file you will put on a Git branch in Part 2.

## Why notebooks?

A notebook mixes short chunks of code (**code cells**) with explanatory text (**markdown cells**), and shows the output of the code, such as numbers, tables and figures, right below it. Your analysis, its results and your explanation live in one file that you can share. A reader can follow your reasoning step by step and see exactly which code produced which figure. That's why notebooks are the standard in data science, and why everything in this course is a notebook.

## Start a notebook

Open a terminal and use `cd` to go to the folder where you want to work (for example `cd ~/Documents`). Then type

`jupyter notebook` (or `jupyter lab`)

Both start Jupyter: `jupyter notebook` gives the classic, simpler interface, and `jupyter lab` a fuller one with a file browser and tabs. Either is fine for this course. The terminal prints a few lines, including an address starting with `http://localhost:8888`, and keeps running: leave that terminal window open for as long as you use Jupyter (closing it stops Jupyter), and open a second terminal window for Git later.

Jupyter opens in your web browser. Don't be fooled: nothing is happening on the web. The address bar starts with `localhost`, which means your own computer; the browser is just the window Jupyter uses to show you things.

If the terminal says `jupyter: command not found` (or "not recognized" on Windows), the terminal cannot see your Anaconda installation. On Windows, open the **Anaconda Prompt** from the Start menu and try again; on a Mac, close and reopen Terminal, or start Jupyter from the Anaconda Navigator app. If the browser does not open by itself, copy the `http://localhost:8888/...` address from the terminal into your browser.

Select **New → Python 3** to start a notebook (in newer versions this is **New → Notebook**, after which Jupyter asks you to pick a kernel: choose Python 3). Rename it `myFirstBranchNotebook.ipynb` by clicking on the title "Untitled" at the top of the page (or **File → Rename**). Spell it exactly like this: you will use it in Part 2, and the Git commands there refer to this name.

## Code cells share one program

Type `ans = 42` in the first cell and press `shift-enter`, which runs the cell and moves to the next one. Nothing is printed, because an assignment does not produce output. In the next cell type `type(ans)` and run it. Below the cell you should see `int`, short for integer.

The second cell knows `ans` because all the cells in a notebook make **one single program**: each cell sees everything done by the cells already run. The order in which you *ran* the cells matters, not the order on the page. The number in square brackets to the left of each code cell, such as `[1]` and `[2]`, records that order.

**Try it:** change the first cell to `ans = 'forty-two'` but do *not* run it. Run the second cell again. What does it print, and why? Now run the first cell, then the second. This is the most common source of "my notebook is behaving strangely" moments.

The software that runs your code and remembers your variables is called the **kernel**. If a notebook behaves strangely, use **Kernel → Restart & Run All** (in newer versions, **Kernel → Restart Kernel and Run All Cells…**). This wipes the kernel's memory and runs every cell from the top, in order, so the notebook behaves exactly as a reader would see it. Do this before you hand in or share any notebook.

## Markdown cells

Make a new cell and turn it into a markdown cell (press `esc`, then `m`). Type:

```
# My first branch notebook
Some text with a word in **bold**, and a list:

* one
* two
```

Run it with `shift-enter`. Instead of code output, the cell turns into formatted text: a large heading, a sentence with **bold**, and a bulleted list. The `#` makes a heading (`##` a smaller one), `**` around a word makes it bold, and `*` at the start of a line makes a bullet. To edit the cell again, double-click it.

Markdown cares about spaces and blank lines, just like Python. For example, if you remove the blank line before `* one`, the list may run into the sentence above it. GitHub's [markdown guide](https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax) shows everything you can do.

## Edit mode and command mode

A notebook has two modes, and knowing which one you are in explains most keyboard surprises.

Click inside a cell and you are in **edit mode**: you can type in it, and the cell usually has a coloured border or a blinking cursor. Press `esc` and you are in **command mode**, where single keys act on whole cells instead of typing letters; press `return` (enter) to go back to edit mode. The command-mode keys worth learning today:

| key | what it does |
|---|---|
| `a` / `b` | insert a cell above / below |
| `m` / `y` | make the cell markdown / code |
| `x` / `c` / `v` | cut / copy / paste a cell |
| `d d` | delete a cell (press `d` twice) |
| `z` | undo the last cell deletion |
| `shift-enter` | run the cell and move to the next one |

If letters you type end up doing strange things to your cells, you are in command mode: click inside the cell, or press `return`, before typing. If pressing `b` types the letter "b" instead of adding a cell, you are in edit mode: press `esc` first.

**Try it:** using only the keyboard, add a cell below, make it markdown, type a sentence, run it, then delete it with `d d` and bring it back with `z`.

## Save as PDF

When someone wants a PDF (Canvas assignments sometimes do), the simplest way is your browser's **File → Print… → Save as PDF** while the notebook is open. (The [full review](reference/JupyterNotebooks_FullReview.ipynb) shows the nicer `nbconvert` route, which needs extra software.)

Save your notebook (**File → Save**, or `control-s` on Windows and Linux, `command-s` on Mac), and keep it: in Part 2 it becomes the file you add on your branch. Remember which folder you saved it in.

You are now back in the notebook habit. Next, let's see how to put that notebook into a repository *safely*, using a branch.

---

# Part 2: Branches and pull requests

## Git branches

Branches are a way to safely work on your code (or someone else's) without risking breaking anything. They allow you and your collaborators to explore different versions of the code without affecting the main version of the repository.

We think about Git branches using a tree as a metaphor: you grow a new branch and work on it without affecting the main trunk. The trunk changes only if you decide to **merge** the branch back into it.

When you make a branch and start working on it, your commits go onto that branch only, so the current (presumably working) version on `main` stays untouched. Once you have added whatever new things you want, debugged them, and verified that they work the way you want, you merge your changes back into the main code.

In practice, a branch is simply a name that points to a line of commits. Making a branch is instant and costs nothing, so people make them all the time: one per new feature, bug fix or experiment.

[Here is some technical documentation](https://git-scm.com/docs/git-branch) on Git branching, if you'd like to go deeper.

Here is the plan for Part 2, which you will repeat in Part 3 and in your project all semester:

1. Make a repo on GitHub (it starts with one branch, `main`).
2. Clone it to your computer.
3. Make a new branch and switch to it.
4. Add your notebook on the branch, commit, and push the branch to GitHub.
5. Open a **pull request** on GitHub asking to merge your branch into `main`.
6. Merge the pull request, then clean up the branch.

### Make a new repo on GitHub

This is just for the class exercise, so you can name it anything you want. In this example it is called "classBranchTest". (Use a new repo rather than the one from the previous tutorial (tu01), so the history stays easy to read.)

Tick the box for adding a README file (you should always have a README file, in our opinion). Notice that near the bottom GitHub says

> This will set `main` as the default branch. Change the default name in your settings.

So even though we have not created any branches ourselves yet, we already have a branch called `main`. You can change its name to anything you want, but `main` is the usual choice. Think of this main branch as the trunk.

By convention, `main` holds the working, most polished, bug-free version of your code: the "production" version, if you will. It's the version of your project that you would show off to friends and family, and it is also the version that you want to make sure *not* to mess up!

### Add a file

In your new repo, click the **Add file** button and select **Create new file**. Notice that right where you name the file, GitHub tells you that it is creating the file in the `main` branch. See Figure 1.

![New File](images/newFileInMain.png)

As you can see, the example adds a new Markdown (`.md`) file with one line in it. Do the same with any name and line you like.

When you click **Commit changes** to save your new file, GitHub gives you a couple of options (see Figure 2):

![File Save Options](images/newFileSaveOptions.png)

The default option is to commit the file directly to the `main` branch. This is just like doing a commit from the command line on a local repo: it makes the file an official member of the repo's history. Note that GitHub has written a commit message for you, which you can change if you wish.

The other option, "Create a new branch for this commit and start a pull request", is actually a shortcut for what we will do by hand today. It comes in handy when you are working with someone else and you're adding a file that you want them to look at before it becomes an official member of the repo.

Keep the default option and save the file.

We now have a new repo with one branch, `main`, that has two files in it (the README and the one you just created).

### Clone the repo to your local machine

You know how to do this! Open a terminal in (or navigate a terminal to) your GitHub folder, for example with `cd ~/Documents/GitHub`, and get gitting:

`git clone https://github.com/...`

where the rest of the address is the path to your new repo on GitHub, of course (copy it from the green **Code** button on the repo page).

We now have both a remote (GitHub) and a local version of our repo, each of which has one branch, `main`, with two files in it. Move into the new local copy with `cd` and the repo's name (for example `cd classBranchTest`).

Let's look at the files:

`ls -a`

The `-a` shows **a**ll files and directories, including hidden ones (on Mac and Linux, files whose names start with a dot are hidden from a plain `ls`). This should show 1) the README file, 2) the other file you made, and 3) the magic `.git` folder, which is where Git keeps the repo's whole history and settings, and which tells us that the folder is a Git repo. (You will also see `.` and `..`, which mean "this directory" and "the directory above". In PowerShell, use `ls -Force` instead of `ls -a`.) Never edit or delete the `.git` folder by hand.

Now let's check the branches in our local repo. There should be only one, `main`, but let's confirm:

`git branch`

`git branch` with nothing after it lists your local branches. You should see a single line, `* main`. The `*` marks the branch you are currently on. (If the list ever fills the screen and shows a `:` at the bottom, press `q` to get your prompt back.)

---

### Make a new branch

We can make a new branch like this:

`git switch -c <new_branch_name>`

`git switch` moves you from one branch to another. The `-c` means **c**reate a new branch first, so the whole command reads as "create a new branch called `<new_branch_name>` and switch to it". The angle brackets are a placeholder: replace `<new_branch_name>` (brackets included) with the name you want. Branch names cannot contain spaces; use dashes or capital letters instead.

(You may also see `git checkout -b <new_branch_name>` in older tutorials and on Stack Overflow. It does the same thing; `git switch` is the newer, clearer command. If your Git is very old and says `switch` is not a git command, use the `checkout` version or update Git.)

So let's make a new branch called "tempBranch":

`git switch -c tempBranch`

Git replies `Switched to a new branch 'tempBranch'`. Let's verify with

`git branch`

You should now see both `main` and your new `tempBranch`, and `tempBranch` should have a `*` in front of it (and may be coloured) to show that it's the branch you are currently working on. At this moment the two branches are identical: `tempBranch` starts as an exact copy of `main`, and only the commits you make from now on will make them differ.

### Add your notebook to your new branch

Copy (or move) the `myFirstBranchNotebook.ipynb` notebook you made in Part 1 into the repo folder. You can do this in Finder or File Explorer, or open the repo folder in Jupyter. Open the notebook, add a markdown cell at the top that says what the repo is for (for example, "Practice repo for Git branches in FDS II"), and save it.

Run `git status`: the notebook appears under `Untracked files`, because Git has never seen it before. Don't forget to add the file to your repo!

`git add myFirstBranchNotebook.ipynb` (add a specific file)

or

`git add -A` (add **a**ll new, changed and deleted files in the repo at once)

`git add -A` is convenient, but run `git status` first so you know what it will include. Either way, `git status` should now list the notebook under `Changes to be committed`.

And then commit:

`git commit -m "Add my first branch notebook"`

Git replies with something like `[tempBranch 1a2b3c4] Add my first branch notebook` and `1 file changed`. Notice the branch name in the brackets: this commit lives on `tempBranch`, not on `main`.

**Check your understanding:** if you ran `git switch main` now, would `myFirstBranchNotebook.ipynb` be in the folder? (No: on `main` the commit that added it doesn't exist yet. Try it with `ls`, then come back with `git switch tempBranch`. Git really does swap the files in your folder when you switch branches.)

### Push your new branch to GitHub

We can now push our new branch up to GitHub! We can't just do a `git push` however, because GitHub doesn't know about our new branch yet. (If you try, Git refuses with `fatal: The current branch tempBranch has no upstream branch` and helpfully suggests the right command.) We have to give `push` some extra arguments to set up a matching **upstream** branch on GitHub, like this:

`git push --set-upstream origin tempBranch`

This pushes your new branch (here called "tempBranch") to `origin` (your repo on GitHub), creating a branch with the same name there, and links the two. The output ends with lines like `* [new branch] tempBranch -> tempBranch` and `branch 'tempBranch' set up to track 'origin/tempBranch'`. From now on, when you want to push from this branch, you can just type

`git push`

or

`git push origin`

You only need `--set-upstream` the first time you push a new branch. (`-u` is a common shortcut for `--set-upstream`.)

### Check your repo on GitHub

If you now go to your repo on GitHub (and maybe refresh the tab), you'll see a message like the one in Figure 3.

![Branch update message](images/pushBranchVerification.png)

GitHub is telling you that the branch on GitHub has had recent pushes, and asking whether you want to create a "pull request". You can also click the branch menu (it says `main`) near the top left of the file list to see both branches, and switch the view to `tempBranch` to see your notebook there. Switch back to `main` and notice that the notebook is not there yet.

(If you don't see the yellow message, don't panic. Just check in the branch menu that your new branch is there, and then move on to pull requests.)

### Pull requests

What are pull requests? Why not just push changes straight to the main branch?

Remember that the two main purposes of branches are to

* allow for collaboration
* make it hard for you to mess up the main branch

A **pull request** (often shortened to **PR**) is a request, made on GitHub, to merge the commits on one branch into another, usually into `main`. It tells everybody in the project (just you, in this case) that you have made changes that you think are good and would like them to be pulled into the main branch. The pull request page shows exactly which lines changed, lets people comment and discuss, and has a button to do the merge once everyone agrees.

Technically, Git lets you push straight to `main` (that is what you did in the previous tutorial, tu01), and on your own repo nothing stops you. But on shared projects, teams agree, and often set GitHub rules, that every change reaches `main` only through a reviewed pull request. It is a habit worth building now, even when you are your own reviewer.

### Making our pull request

There are a few ways to make a pull request. If you see the yellow message from Figure 3, its **Compare & pull request** button is the quickest. Another way is to go to the **Pull requests** tab on your repo page and click the big green **New pull request** button on the far right (see Figure 4).

![New pull request](images/createPullRequest.png)

Next, you'll be asked to specify what you want pulled into what (see Figure 5).

![Specifying branches to compare](images/comparingChanges.png)

The **base** branch is the one that will receive the changes, and the **compare** branch is the one that has them. The `main` branch will already be selected as the base, so select your new branch (`tempBranch`) as the compare branch. GitHub then shows the commits and the files that would change. (Notebooks are stored as text with a lot of extra structure, so the changes may look messy on GitHub; that is normal.)

Click **Create pull request**, give it a short title (for example "Add my first branch notebook") and, in the description box, a sentence saying what the change does and why. Then click **Create pull request** again. Your pull request now has its own page, with a number such as `#1`.

### Accepting the pull request and merging the changes

Everybody on the project now has a chance to look at the changes and discuss them. In a team, this is where a teammate reads the **Files changed** tab and leaves comments. Once it's agreed that the changes are good to go and should be pulled in, it's time to merge!

On the pull request page, you keep clicking the big green buttons:

* **Merge pull request**, and then
* **Confirm merge**

Why all the steps? Because the main branch is considered sacred! It's the copy of your work that you absolutely positively don't want to mess up. That's why GitHub wants to make extra sure that you mean to change it.

Once you confirm the merge, you'll be greeted with a message like the one in Figure 6:

![Merge complete](images/pullMerged.png)

Go to the **Code** tab: `myFirstBranchNotebook.ipynb` is now on `main`.

### Deleting the temporary branch

Now that you've made your changes and merged them into the main branch, we can delete our temporary branch. Its job is done, and deleting finished branches keeps the list of branches short and meaningful.

As you can see in Figure 6, once you confirm the merge, GitHub gives you a **Delete branch** button that deletes GitHub's copy of the temporary branch. Click it, and you're done on GitHub.

Now we just have to remove the temporary branch on our computer, the local version. (We don't *have* to, but just like doing the dishes or tidying your room, there are things you don't **have** to do but really should.)

Pop back into the terminal, inside your repo folder. You cannot delete the branch you are standing on, and you are still on `tempBranch` (you have it "checked out"), so first switch back to the main branch:

`git switch main`

Your local `main` doesn't yet know about the merge that happened on GitHub, so bring it up to date with

`git pull`

(You should see `Fast-forward` and the notebook's name. Run `ls` and the notebook is there, now on `main`.)

And now you can delete the temporary branch:

`git branch -d tempBranch`

(Remember, the branch here is named "tempBranch", and `-d` is for **d**elete.) Git replies `Deleted branch tempBranch`. Run `git branch` once more: only `* main` is left. You have completed a full branch → pull request → merge cycle!

If Git refuses with `error: the branch 'tempBranch' is not fully merged`, it is protecting you from losing commits that are not on `main`. Usually it means you skipped the `git pull` step: pull, then try again. (If you are sure the work is safely merged on GitHub, `git branch -D tempBranch`, with a capital `D`, deletes it anyway.)

---

# Part 3: Pull requests in pairs

So far you have made pull requests to yourself. In a team, pull requests are how you **propose** changes to a shared repository, and how your teammates **review** them before they reach `main`. This part is a small rehearsal of how your group project will run.

Pair up with a classmate. You will each play both roles: the **contributor**, who proposes a change to the partner's repo, and the **reviewer**, who checks and merges the partner's change into their own repo. Steps 2–6 happen on your partner's repo; steps 7–8 happen on your own.

1. **Give access.** On GitHub, open your repo from Part 2, go to **Settings → Collaborators** (it may be listed under **Access** in the left sidebar), click **Add people**, and add your partner by their GitHub username. Your partner accepts the invitation (it arrives by email and on GitHub's notifications page). Until they accept, they won't be able to push to your repo.
2. **Clone your partner's repo** to your computer: get its address from the green **Code** button on *their* repo page and run `git clone` with it. Do this from your GitHub folder, not from inside your own repo (run `pwd` first if you are not sure where you are), then `cd` into the new folder.
3. **Make a branch** in your partner's repo named after you, for example `git switch -c add-yourname` (with your own name in place of `yourname`).
4. **Add something to the notebook.** Open your partner's `myFirstBranchNotebook.ipynb` in Jupyter, add a markdown cell that introduces you and a code cell that prints a fun fact (for example, `print("I have been to 14 countries")`), run them, and save.
5. **Commit and push** your branch: `git commit -am "Add a cell from yourname"`, then `git push --set-upstream origin add-yourname`. (`-am` is `-a` and `-m` written together: commit all changes to tracked files, with this message. That is enough here because the notebook is already tracked.) If the push says `Permission denied` or `403`, your partner's invitation has not been accepted yet: check step 1.
6. **Open a pull request** on GitHub, on your partner's repo, from your branch into `main`, with a sentence saying what you changed. Keep the browser address of this pull request: you will hand it in.
7. **Review your partner's pull request on your own repo.** Open the **Pull requests** tab of *your* repo and click your partner's pull request. Look at the **Files changed** tab to see what they added. Leave a friendly comment (for example, thank them and mention something you liked), then use **Review changes → Approve**, and merge it with **Merge pull request → Confirm merge**. Then click **Delete branch** to delete their branch on GitHub.
8. **Update your local copy** of your own repo: `cd` into your own repo folder, then `git switch main`, then `git pull`. Open the notebook in Jupyter and check that your partner's cells are there.

If you and your partner edit the same lines, GitHub may report a **conflict**: two changes that Git cannot combine automatically, because both touched the same part of the file. Don't panic: GitHub shows the two versions side by side and lets you choose. Ask us and we will resolve it together.

**Check your understanding:** in step 7, what would have happened to your `main` branch if your partner had pushed a mistake directly to it instead of opening a pull request? What does the pull request give you the chance to do?

---

## Summary

Today you refreshed Jupyter notebooks and learned how to safely make changes to a project. To do this, you

* make a new temporary branch that serves as your "scratch paper" (`git switch -c <name>`)
* make changes on the temporary branch, commit them, and push the branch (`git push --set-upstream origin <name>`)
* create a pull request, which asks for your changes to be merged into the main branch
* review and merge the pull request on GitHub, and delete the branch there
* switch back to the main branch, pull, and delete the local branch (`git switch main`, `git pull`, `git branch -d <name>`)

Working in pairs, you also proposed a change to someone else's repository and reviewed theirs: the everyday workflow of data science teams, and of your group project.

Resolving conflicts is the one thing we only touched on. GitHub makes it fairly easy, and we will practise it as it comes up in your projects.

### Common mistakes to avoid

- **Committing on the wrong branch.** Before you commit, check the `*` in `git branch` (or the first line of `git status`). Make the branch *before* you start editing.
- **Plain `git push` on a brand-new branch.** The first push of a new branch needs `--set-upstream origin <name>`.
- **Forgetting to pull after merging on GitHub.** Your local `main` only learns about the merge when you `git pull`.
- **Cloning a repo inside another repo.** Always clone from your general GitHub folder; check with `pwd`.
- **Editing a notebook in two places at once.** If you and a partner change the same cell, you will get a conflict. Talk to each other about who edits what.

### Coming up next

In the next tutorial, *Python review: objects, types, ifs, loops and functions* (tu03), you will open notebooks again for a **Python review**: objects, types, `if` statements, loops and functions. From then on, every tutorial is a notebook, and branches and pull requests are how your group will share its project work, so keep today's commands handy (the [branch commands](reference/GitBranchCommands.md) sheet has them all).

---

## What to turn in

Submit on Canvas:

1. The link to your repository from Part 2, showing `myFirstBranchNotebook.ipynb` on `main`, with your partner's cells merged in.
2. The link to the pull request you opened on your partner's repository (from Part 3, step 6).
