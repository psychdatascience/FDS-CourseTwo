# Jupyter notebooks, Git branches and pull requests

This class has three parts. **Part 1** is a quick refresher on Jupyter notebooks, the home base for all our work. In **Part 2** you learn Git branches and pull requests on your own repository, and the file you add on your branch is a notebook you make in Part 1. In **Part 3** you work in pairs: you propose a change to your partner's repository with a pull request, and your partner reviews and merges it. This is exactly how your group will work on its project.

---

### Learning goals

- Create, run and save a Jupyter notebook, and move quickly between markdown and code cells
- Understand what Git branches are for
- Create, switch, push, merge and delete branches
- Make, review and merge a pull request, including on someone else's repository

### Prerequisites

- Internet access
- Anaconda (Python and Jupyter), a Linux/Unix terminal, Git and a GitHub account
- The [terminal, Git and GitHub warm-up](tu02_re_GitGitHub.md) from the previous class
- Optional, the long version of Part 1: [the full Jupyter notebook review](tu04_re_JupyterNotebooks.ipynb), including how to make PDFs with `nbconvert`
- Reference sheets: [Git commands](tu02_re_GitCommands.md), [Git glossary](tu02_re_GitGlossary.md), [branch commands](tu03_re_GitBranchCommands.md)

---

# Part 1: Jupyter notebooks in ten minutes

## Why notebooks?

A notebook mixes short chunks of code (**code cells**) with explanatory text (**markdown cells**), and shows the output of the code, such as numbers, tables and figures, right below it. Your analysis, its results and your explanation live in one file that you can share. That's why notebooks are the standard in data science, and why everything in this course is a notebook.

## Start a notebook

Open a terminal, `cd` to the folder where you want to work, and type

`jupyter notebook` (or `jupyter lab`)

Jupyter opens in your web browser. Don't be fooled: nothing is happening on the web. The address bar starts with `localhost`, which means your own computer. Select **New → Python 3** to start a notebook. Rename it `myFirstBranchNotebook.ipynb` (you will use it in Part 2).

## Code cells share one program

Type `ans = 42` in the first cell and press `shift-enter`, which runs the cell and moves to the next one. In the next cell type `type(ans)` and run it.

The second cell knows `ans` because all the cells in a notebook make **one single program**: each cell sees everything done by the cells already run. The order in which you *ran* the cells matters, not the order on the page. If a notebook behaves strangely, use **Kernel → Restart & Run All** to run it cleanly from the top.

## Markdown cells

Make a new cell, turn it into a markdown cell (press `esc`, then `m`), and type:

```
# My first branch notebook
Some text with a word in **bold**, and a list:

* one
* two
```

Run it with `shift-enter`. Markdown cares about spaces and blank lines, just like Python. GitHub's [markdown guide](https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax) shows everything you can do.

## Edit mode and command mode

Click inside a cell and you are in **edit mode** (you can type in it). Press `esc` and you are in **command mode**, where single keys act on whole cells; press `return` to go back to edit mode. The command-mode keys worth learning today:

| key | what it does |
|---|---|
| `a` / `b` | insert a cell above / below |
| `m` / `y` | make the cell markdown / code |
| `x` / `c` / `v` | cut / copy / paste a cell |
| `d d` | delete a cell |
| `z` | undo the last cell deletion |
| `shift-enter` | run the cell and move to the next one |

## Save as PDF

When someone wants a PDF, the simplest way is your browser's **File → Print… → Save as PDF**. (The [full review](tu04_re_JupyterNotebooks.ipynb) shows the nicer `nbconvert` route, which needs extra software.)

Save your notebook, and keep it: in Part 2 it becomes the file you add on your branch.

---

# Part 2: Branches and pull requests

## `git` Branches

Branches are a way to safely work on your code (or someone else's) without risking breaking anything. Branches allow you or your collaborators to explore different versions of the code without affecting the main code repository. 

We conceptualize `git branches` using the tree as a metaphor, you create a new tree branch and work on that without affecting the main tree trunk. You change the tree trunk only if you decide to merge the branch with the main repository (the tree trunk).

When you make a branch and start working on it, you are working on *copies* of your stuff without messing up the current (presumably working) versions. Once you have added whatever new stuff you want to your code, debugged it, and verified that's working the way you want, then you can *merge* your changes back into the main code.

[Here is some technical documentation](https://git-scm.com/docs/git-branch) on `git branching`


### Make a new repo on GitHub

This is just for the class exercise, so you can name it anything you want. I named mine "classBranchTest".

Select the box for adding a README file (you should always have a README file in my opinion). Notice that near the bottom it says

>This will set  main as the default branch. Change the default name in your settings.

So this means that, even though we have not manually created any branches yet, we already have a "branch" called "main". You can actually change the name to anything you want, but "main" is good. You can think of this main branch as the "trunk". 

As the name suggests, this is the functioning, most-polished, bug-free version of your code - the "production" version if you will. It's the version of your project that you would show off to friends and family, and it is also the version that you want to make sure and *not* mess up!

### Add a file

In your new repo, hit the "Add file" button and select "Create new file". Notice that right where you name the file, GitHub tells you that it is creating file in the "main" branch. See Figure 1.

![New File](images/newFileInMain.png)

As you can see, I added a new markdown (.md) file and added a line to it.

When you scroll down to save your new file, notice that it gives you a couple options (See Figure 2):

![File Save Options](images/newFileSaveOptions.png)

The default option is to commit the file to the main branch - the commit is just like doing a commit from the command line on a local repo - it makes the file an official member of the repo (and note that GitHub has generated a commit message for you, which you can change if you wish).

The other option, "create a new branch for this commit and start a pull request", is actually a short-hand version of what we will be doing today. This option comes in handy when you are working with someone else and you're adding a file that you want them to take a look at before anointing it an official member of the repo.

Keep the default option and save the file.

We now have new repo with one branch in it - the "main" branch - that has two files in it (the README and the one you just created).

### Clone the repo to your local machine

You know how to do this! Open a terminal in (or navigate a terminal to) your GitHub folder, and get gitting:

`git clone https://github.com/...` (where the rest of the address is the path to your new repo on GitHub, of course).

We now have both a remote (GitHub) and a local version of our repo, each of which has one branch - main - with two files in it. Let's look at the new local version (`cd` into the new repo).

Let's look at the files:

`ls -a` (the "-a" shows all files and directories, including hidden ones)

This should show us that we have 1) the README file, 2) the other file we made, and 3) the magic .git folder, which tells us that the folder is also an official git repo.

Now let's check the branches on our local repo. There should be only one, "main", but let's confirm:

`git branch`

--- 

### Make a new branch

We can make a new branch like this:  
`git switch -c <new_branch_name>`  

The `-c` means **c**reate a new branch, so the whole command can be thought of as "Create a new branch called <new_branch_name> and switch to it".

(You can also use `git checkout -b <new_branch_name>`, but that's old-school.)

So let's make a new branch called "tempBranch":

`git switch -c tempBranch`

Let's 

`git branch` to verify! 

You should now see a main branch as well as your new tempBranch, and the tempBranch should have a "*" in front of it (and may be colored) to indicate that it's the branch in which we are currently working.

### Add your notebook to your new branch

Copy (or move) the `myFirstBranchNotebook.ipynb` notebook you made in Part 1 into the repo folder. Add a markdown cell at the top that says what the repo is for, and save it.

Don't forget to add the file to your repo!

`git add myFirstBranchNotebook.ipynb` (add a specific file)

or

`git add -A` (add all new and changed files)

And then commit:

`git commit -m "Add my first branch notebook"`

### Push your new branch to GitHub

We can now push our new branch up to GitHub! We can't just do a `git push` however, because GitHub doesn't know about our new branch yet. We have to use arguments to `push` to tell it to set up an "upstream" version on GitHub. Like this:

`git push --set-upstream origin tempBranch`

This pushes your new branch (mine is called "tempBranch") and makes it the "upstream" version tagged as origin. So, from now on, when you want to push, you can just 

`git push` 

or 

`git push origin`

### Check your repo on GitHub

If you now go to GitHub (and maybe refresh the tab), you'll see a nice message something like in Figure 3.

![Branch update message](images/pushBranchVerification.png)

So GitHub is telling you that the branch on GitHub has been updated recently, and asking you whether you want to create a "pull request".

(If you don't see the message, don't panic. Just verify that your new branch is there, and then move on to pull requests.)

### Pull requests

What are "pull requests"? Why can't I just push my changes to the main branch?

Remember that the two main purposes of branches are to

* allow for collaboration
* make it hard for you to mess up the main branch
    
To do this, GitHub doesn't allow you to simply push changes into the main branch. Rather, you create a "pull request". The pull request tells everybody in the project (just you, in this case) that you have made changes that you think are good, and would like them to be pulled into the main branch. 

### Making our pull request

There are a few ways to make pull requests. One way is to go to the "Pull requests" tab on your repo page, and hit the big green "New pull request" button on the far right (See Figure 4).

![New pull request](images/createPullRequest.png)

### Accepting the pull request and merging the changes

Everybody on the project now has a chance to look at the changes and discuss them. Once it's agreed that the changes are good to go and should be pulled in, it's time to merge!

Once you hit that button, you'll be given a chance to specify what you want pulled into what (See Figure 5).

![Specifying branches to compare](images/comparingChanges.png)

The main branch will already be selected as the base branch, and you should select your new branch as the comparison branch. After this, you just keep hitting the big green buttons... you'll be asked to

* View the pull request
* Merge the pull request and, finally, 
* Confirm the merge

Why all the steps? Because the main branch is considered sacred! It's the copy of your stuff that you absolutely positively don't want to mess up! That's why GitHub wants to make extra-super-sure that you want to change it.

Once you confirm the merge, you'll be greeted with the message (See Figure 6):

![Merge complete](images/pullMerged.png)

### Deleting the temporary branch

Now that you've made your changes and merged them into the main branch, we can delete our temporary branch. 

As you can see, once you confirm the merge, GitHub gives you a button to delete GitHub's copy of the temporary branch. Hit the delete button, and you're done on GitHub.

Now, we just have to remove the temporary branch on our computer - the local version. (We actually don't *have* to, but just like doing dishes or cleaning your room, there are things you don't **have** to do, but you really should do...)

Pop back into the terminal on your GitHub repo. You can delete your temporary branch with:

`git branch -d tempBranch` 

(remember, I named my branch "tempBranch", and the `-d` is for "delete")

But, if you are still working in your temporary branch (if you have it "checked out"), you need to switch back to the main branch before you can delete:

`git switch main`

And now you can delete the temporary branch.

`git branch -d tempBranch` 

---

---

# Part 3: Pull requests in pairs

So far you have made pull requests to yourself. In a team, pull requests are how you **propose** changes to a shared repository, and how your teammates review them before they reach `main`. Pair up with a classmate. You will each do both roles.

1. **Give access.** On GitHub, open your repo from Part 2, go to **Settings → Collaborators**, and add your partner. Your partner accepts the invitation (it arrives by email and on GitHub).
2. **Clone your partner's repo** to your computer (into your GitHub folder, not inside your own repo).
3. **Make a branch** in your partner's repo named after you, for example `git switch -c add-yourname`.
4. **Add something to the notebook.** Open your partner's `myFirstBranchNotebook.ipynb`, add a markdown cell that introduces you and a code cell that prints a fun fact, run them, and save.
5. **Commit and push** your branch: `git commit -am "Add a cell from yourname"`, then `git push --set-upstream origin add-yourname`.
6. **Open a pull request** on GitHub from your branch into `main`, with a sentence saying what you changed.
7. **Review your partner's pull request on your own repo.** Look at the **Files changed** tab, leave a friendly comment, approve it, and merge it. Then delete the branch on GitHub.
8. **Update your local copy** of your own repo: `git switch main`, then `git pull`. Open the notebook and check that your partner's cells are there.

If you and your partner edit the same lines, GitHub may report a **conflict**. Don't panic: GitHub shows the two versions side by side and lets you choose. Ask us and we will resolve it together.

---

## Summary

Today, we refreshed Jupyter notebooks and learned how to safely make changes to a project. To do this, we 

* make a new temporary branch that serves as our "scratch paper"
* switch to the temporary branch
* make changes on the temporary branch, commit and push them
* create a pull request, which asks the main branch to please incorporate your changes
* review and merge the pull request on GitHub
* switch back to the main branch, pull, and delete the temporary branch

Working in pairs, you also proposed a change to someone else's repository and reviewed theirs: the everyday workflow of data science teams, and of your group project.
    
Resolving conflicts is the one thing we only touched on. GitHub makes it fairly easy, and we will practice it as it comes up in your projects.

---

## What to turn in

Submit on Canvas:

1. The link to your repository from Part 2, showing `myFirstBranchNotebook.ipynb` on `main`, with your partner's cells merged in.
2. The link to the pull request you opened on your partner's repository.
