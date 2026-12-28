# The terminal, Git and GitHub: a warm-up

**Before you start (optional):** the [background reading for this tutorial](readings/tu01_re_GitGitHub_Reading.md) tells the history of the ideas and tools, adds extra code examples, and helps you prepare for the in-class exercise.

**Videos for this tutorial (optional):**

- On Canvas, in this class's module: *Git and GitHub* (5 min), *The Git and GitHub workflow* (11 min; a shorter FDS I version is 5 min), *The file system* (10 min) and its follow-up (8 min).
- Short how-tos on YouTube: [sign in to GitHub](https://www.youtube.com/watch?v=KGLG-0VIEDM), [create a repository](https://www.youtube.com/watch?v=2RjRdYPjjD8), [create a new file](https://www.youtube.com/watch?v=hKj0bay-39A) and [edit a Markdown file](https://www.youtube.com/watch?v=p1HxXwKJrp4) on the GitHub website, [clone a repository on a Mac](https://www.youtube.com/watch?v=G931KZx4Rhc), [create a GitHub access token](https://www.youtube.com/watch?v=WmDTEADPahg), and [make a GitHub résumé repository](https://www.youtube.com/watch?v=qijRlJpBm9A).

> **Rules for this tutorial and its exercise.**
>
> - **No AI tools.** Please do not use ChatGPT, Claude, Gemini, GitHub Copilot, or AI features built into an editor, notebook or browser to write, fix or explain your code or your answers.
> - **Only the tools this tutorial asks for.** Use the terminal (and, where the tutorial says so, GitHub or Jupyter in your web browser). IDEs and code editors (such as VS Code, PyCharm, Spyder or Cursor) are not allowed.
> - **Nothing else open.** Keep only this tutorial and the tools it asks you to use open on your computer, and please close all other windows and browser tabs.
>
> Working through these problems yourself is how the skills stick, and the instructor and TAs are always glad to help, in class and in office hours.

Welcome back! This first tutorial, which you work through on your own before our first class, wakes up two sets of muscles from FDS I that you will use in every single class this semester.

In **Part 1** you explore your computer's file system from the **terminal** (the text window where you type commands instead of clicking) and hunt for a few hidden "easter eggs": the places where everyday commands, and Python itself, actually live on your computer. In **Part 2** you practise the everyday **Git** and **GitHub** workflow that keeps your projects, and their whole history, safely backed up. Everything happens in the terminal and on the GitHub website: there is no Python to write yet.

### Why this matters for a psychologist or neuroscientist

Imagine you are a research assistant in a lab that studies memory. Over a semester you write a Python script that cleans the reaction times from 60 participants, then a notebook that makes the figures for a poster. Two weeks before the conference, your laptop dies, or you "improve" the script and suddenly the figures no longer match what you showed your advisor last month. With Git and GitHub, neither of these is a disaster: every version of every file is saved, labelled with a short message, and stored on GitHub's servers, so you can get your work back on any computer and see exactly what changed and when.

The terminal matters for the same reason. Real research data live in folders and files, often thousands of them (one per participant, per session, per brain scan), and the tools that process them (Git, Python, brain-imaging software, the computers your lab may use for large analyses) are driven from the terminal. Knowing where you are in the file system, and how to find things, saves you hours of confusion later.

---

### Learning goals

By the end of this tutorial you will be able to:

- Navigate the file system from the terminal (`pwd`, `cd`, `ls`, `find`)
- Create a repository on GitHub and clone it to your computer
- Track, commit and push changes with `git add`, `git commit` and `git push`
- Bring changes from GitHub to your computer with `git fetch`, `git merge` and `git pull`

### How this tutorial is organized

| Part | What you do | Rough time |
|---|---|---|
| Part 1: Explore the file system | Move around with `pwd`, `cd` and `ls`, then hunt for `date`, `cal` and `ipython` with `find` | 30 minutes |
| Part 2: Git and GitHub | Make a repository, clone it, then send changes up to GitHub and bring changes down | 45 minutes |
| What to turn in | A link and three paths, on Canvas | 5 minutes |

Work at your own pace; you can split the work over more than one sitting. If you get stuck on a step for more than a few minutes, write down the command you typed and what the terminal printed, then ask us in office hours or at the start of class: getting unstuck quickly is part of learning these tools, not a sign that you are behind.

Along the way you will find short **Try it** and **Check your understanding** questions. Each takes a minute or two: answer them in your own notes before you read on. They are not handed in, but they are the quickest way to find out whether an idea has really clicked.

### Prerequisites

- Internet access
- **Anaconda** (free at [anaconda.com/download](https://www.anaconda.com/download)), or the smaller Miniconda. It provides Python, Jupyter and the `conda` command, which you will use in the in-class exercise to create the course's Python environment. If you installed it for FDS I, you already have it.
- A terminal and Git:
  - **Mac:** the built-in **Terminal** app (in Applications → Utilities). Git comes with Apple's command-line tools; if typing `git --version` asks you to install them, say yes.
  - **Linux:** any terminal.
  - **Windows:** **Git Bash**, which is installed together with [Git for Windows](https://git-scm.com/download/win), is the one to use, because it understands the same commands as Mac and Linux (the in-class exercise needs it too). PowerShell (inside the Windows **Terminal** app) also works for most of Part 2, but several Part 1 commands behave differently there; we point out the differences as we go.
- A GitHub account (free at [github.com](https://github.com))
- From FDS I, if you want a refresher:
  - [Introduction to the computer file system](https://github.com/psychdatascience/FDS-CourseOne/blob/main/tutorials/tu04_TerminalAndFileSystem.md) and [additional practice](https://github.com/psychdatascience/FDS-CourseOne/blob/main/tutorials/tu04_FileSystemExercises.md)
  - [Introduction to the Unix/Linux terminal](https://github.com/psychdatascience/FDS-CourseOne/blob/main/tutorials/tu04_ShellCommands.md)
  - [Introduction to Git and GitHub](https://github.com/psychdatascience/FDS-CourseOne/blob/main/tutorials/tu02_GitHubOverview.md) and [making a repository](https://github.com/psychdatascience/FDS-CourseOne/blob/main/tutorials/tu03_MakeARepoAndMarkdown.md)
  - [Git via the terminal](https://github.com/psychdatascience/FDS-CourseOne/blob/main/tutorials/tu05_GitViaTerminal.md), [advanced Git](https://github.com/psychdatascience/FDS-CourseOne/blob/main/tutorials/tu05_GitBasicsExercise.md) and [cloning repositories](https://github.com/psychdatascience/FDS-CourseOne/blob/main/tutorials/tu05_GitClone.md)
- Keep the [Git commands](reference/GitCommands.md) and [Git glossary](reference/GitGlossary.md) reference sheets open as you work.

### A few words we will use a lot

- **Directory** is the terminal word for a folder. A **path** is the address of a file or directory, written as directory names separated by `/` (on Windows, PowerShell also accepts `\`). For example, `/Users/yourname/Documents/thesis.docx`.
- Your **home directory** is your own personal folder (on a Mac `/Users/yourname`, on Linux `/home/yourname`, on Windows `C:\Users\yourname`). The shortcut for it is `~`.
- The **root directory**, written `/`, is the very top of the file system: every other directory lives somewhere inside it.
- The **working directory** is the directory your terminal is "standing in" right now. Commands act there unless you give them another path.
- A **repository** (or **repo**) is a project folder whose history Git tracks.
- A **commit** is a saved snapshot of the files in a repo, with a short message describing what changed.
- **GitHub** is a website that stores copies of Git repositories online. **Git** is the program on your computer; GitHub is the service in the cloud. They are related, but not the same thing.

---

# Part 1: Explore the file system

When you open a folder in Finder (Mac) or File Explorer (Windows), you are looking at the same files and directories the terminal shows you, just drawn as icons. In this part you will build a mental map of that structure, from your own home directory up to the root, and then use it to track down where some familiar programs live.

## Your home directory

Open a terminal: **Terminal** on Mac, any terminal on Linux, or **Git Bash** on Windows (see the Prerequisites). When it opens, you will see a **prompt**, a short line of text that usually ends in `$` or `%` (or `>` in PowerShell). The prompt means "I am ready: type a command and press return". Every command below is typed after the prompt and run with the return (enter) key.

First, find out where you are with

`pwd`

`pwd` stands for **P**rint **W**orking **D**irectory. It prints the full path of the directory your terminal is standing in. A freshly opened terminal normally starts in your home directory, so you should see something like `/Users/yourname` (Mac), `/home/yourname` (Linux), `/c/Users/yourname` (Git Bash) or `C:\Users\yourname` (PowerShell).

If you are somewhere else, magically transport yourself home with

`cd ~`

`cd` means **C**hange **D**irectory, and `~` is the shortcut for your home directory. `cd` prints nothing when it works (no news is good news); run `pwd` again to confirm that you moved. If you ever see `No such file or directory`, check the spelling: the terminal is exact about spaces and capital letters.

Now list what is in your home directory with

`ls`

`ls` (short for **l**i**s**t) prints the names of the files and directories in the working directory. Also try

`ls -p`

The `-p` is an **option** (also called a flag): extra letters after a dash that change how a command behaves. With `-p`, `ls` puts a `/` after every name that is a directory, so you can tell folders from files at a glance. (PowerShell does not understand `ls -p`; in PowerShell plain `ls` already shows a `Mode` column where directories start with `d`.)

The purpose of most directories in your home will be clear (for example `Pictures` or `Downloads`), but some may not be (for example `Library` on a Mac, or `AppData` on Windows). Explore these mystery directories: `cd` into one (for example `cd Library`), `ls` to look around, and `cd ..` to go back up one level (`..` always means "the directory that contains this one"). See if you can work out what they are for. You will not break anything by looking: `cd`, `ls` and `pwd` only read, they never change or delete files.

**Try it:** without looking it up, what do you think `cd ..` followed by `pwd` will print if you are in your home directory? Run it and check. Then come back with `cd ~`.

## The root directory

Once you have explored your home directory, pop up to the very top of the file system, the root, with

`cd /`

and look around with `ls` (or `ls -p`). On a Mac you will see directories such as `Applications`, `Library`, `System`, `Users`, `bin` and `usr`; on Linux, `home`, `bin`, `usr` and `etc`. In Git Bash on Windows, `/` is the folder where Git for Windows was installed, and your actual drive is at `/c`.

**Check your understanding:** you start in your home directory, `/Users/yourname`, and type `cd Documents`, then `cd ..`, then `cd /`, then `cd usr`, then `cd bin`. Without running anything, what will `pwd` print now? (On Linux, start from `/home/yourname`; the answer is the same.)

**Check your understanding:** are there directories at the root with the same names as directories in your home folder (for example, `Library` on a Mac)? Why might that be? (Hint: think about which settings and files belong to *you*, and which belong to *every* user of the computer.)

If you find anything interesting along the way, make a note of it and share it with the class.

## Easter egg hunt

Now that you can move around, let's go hunting. Type

`date`

in the terminal and press return. It prints today's date and time. `date` is a **command**, so it has to live as code somewhere on your computer. See if you can find it! Two hints:

- `date` is available to every user of your computer, not just you, so it is not in your home directory.
- It is **compiled** code, meaning it was translated from human-readable source code into instructions the computer runs directly. Compiled programs are called **binaries**, and the directories that hold them are often named `bin`.

You can explore by hand with `cd` and `ls`, or use the `find` command, which searches a directory and everything inside it. It takes the form

`find <path> -name "wantedfile"`

where `<path>` is the directory to start searching from (it searches every directory inside it too), and `-name "wantedfile"` says which name to look for. `find` prints the path of every match, one per line, and prints nothing if there are no matches.

Here are two examples of `find`, run from a home folder. This finds anything named exactly "PythonTesting" in the Documents folder (the `./` at the start of `./Documents` means "starting from the directory I am in now"):

![Simple find](images/Find.png)

The output is one line, `./Documents/PythonTesting`: the one place where something with that exact name exists.

And this finds anything whose name starts with "Python" in the Documents folder:

![Find with a wildcard](images/FindWildcard.png)

This time there are five matches, including files buried several levels deep (like `./Documents/PythonTesting/.idea/PythonTesting.iml`), which shows that `find` looks inside every subdirectory.

The splat (`*`) is a **wildcard**: it matches any run of characters, including none at all. It can also go at the beginning or in the middle, and you can use more than one (so `*.*` matches any file name with a dot in it, such as `notes.txt`). Keep the quotation marks around the name: without them, the terminal tries to expand the `*` itself before `find` ever sees it.

**Check your understanding:** you run `find ~/Documents -name "*.csv"`. Which of these would it print: `~/Documents/data.csv`, `~/Documents/study1/raw/survey.csv`, `~/Desktop/notes.csv`? Why?

A few practical tips for the hunt:

- Searching the whole computer with `find / -name "date"` works, but it is slow, and on a Mac or Linux it prints many `Permission denied` lines for system folders you are not allowed to read. Those messages are harmless. To keep things quick, start with the directories named `bin` that you saw at the root, and the `bin` inside `usr`.
- On a Mac you may also see `Operation not permitted` messages: again harmless, just macOS protecting private folders.
- **Windows:** in Git Bash, `find` works exactly as shown. In PowerShell, `find` is a different program that searches *inside* text files, so it will not work here; and `date` in PowerShell is a built-in shortcut for `Get-Date`, not a separate binary. If you are in PowerShell, `Get-Command date` shows you what `date` really is. This is a good reason to use Git Bash for Part 1.

Once you have found `date`, type `cal` in your terminal. On a Mac or Linux it prints a small calendar of the current month. If you have it, find it too! (On Windows, `cal` may not exist at all; if the terminal says `command not found`, write that down as your answer. If you can't find it and are getting frustrated, ask for help.)

For the last hunt, remember that Python itself is just a program you can launch. So let's find Python! There may be more than one installation on your computer (for example, one that came with your operating system and one installed by Anaconda). Look for **IPython**, a friendlier version of Python for the command line, which is also what Jupyter notebooks run under the hood. Wherever it lurks, the file is called `ipython` (`ipython.exe` on Windows). If you installed Anaconda, look inside your Anaconda folder (often `anaconda3` or `opt/anaconda3` in your home directory).

Once you have found it, run it at the command line by typing its full path (or just `ipython`), and do some Pythony things: try `2 + 2`, `ans = 42`, or `print("hello from IPython")`. Type `exit` to leave IPython and get your normal terminal prompt back.

**Check your answer:** once you have found a program with `find`, you can confirm it with `which date` (Mac, Linux, Git Bash), which prints the path of the copy the terminal actually runs when you type the command. If `which` and your `find` result disagree, you have found a second copy: which one runs depends on your **PATH**, the list of directories the terminal searches, in order, when you type a command name.

You now have a map of your computer in your head: your home directory, the root, and the `bin` directories where programs live. In Part 2 you will use the terminal for its most important job in this course, talking to Git.

---

# Part 2: Git and GitHub

In this part you go through one complete cycle of the workflow you will use all semester. You create a repository on GitHub, make a copy of it on your computer, change files on your computer and send them up to GitHub, and then change files on GitHub and bring them down to your computer. Along the way, `git status` is your best friend: it tells you, in plain English, what Git thinks is going on.

Two terms you will see in every step:

- **Local** means the copy on your computer. **Remote** means the copy on GitHub.
- **origin** is the nickname Git gives to the remote you cloned from. When you see `origin`, read "my repo on GitHub".

## Create a new repo on GitHub

Go to your home page on GitHub (click your profile picture, then **Your repositories**, or go to `github.com` while signed in) and click the green **New** button in the left sidebar.

![new repo](images/NewRepoButton.png)

Name your new repo whatever you want, for example "inClassRep". Tick **Add a README file**, and under **Choose a license** pick "MIT" or one of the "GNU" licenses. A **README** is the front page of your repo: GitHub shows it below the file list, and it tells visitors what the project is. A **license** tells others what they may do with your code; MIT is short and permissive. Then click **Create repository**.

Now edit the README on GitHub: click `README.md`, then the pencil icon, add a line such as "This is an FDS test repo", and click **Commit changes** to save. (On GitHub, saving an edit *is* making a commit.)

A note for later: it is possible to make a new repo on your computer first and then connect it to GitHub, but it is easier to go in the direction we use here, creating the repo on GitHub and cloning it to your computer.

If you have a project that you've been working on outside of Git and GitHub (say, last semester's analysis folder), the easiest thing to do is create an empty repo on GitHub, clone it, copy or move your existing files into the repo folder, and then `git add` them to the repo (you will see `git add` in a few minutes).

## Clone it to your local machine

**Cloning** downloads a complete copy of a GitHub repo, including its whole history, into a new folder on your computer, and remembers where it came from (that remembered address is `origin`).

First, use `cd` to go to the directory where you want the repo to live. Many people keep all their repos together in one folder, such as `~/Documents/GitHub`. If you don't have such a folder yet, you can make one with `mkdir ~/Documents/GitHub` (`mkdir` means **m**a**k**e **dir**ectory).

For example, if your repo is called "tempTest", first move to your GitHub directory:

`cd ~/Documents/GitHub`

And then clone the new repo:

`git clone https://github.com/yourusername/tempTest`

Use your own address instead: on your repo's GitHub page, click the green **Code** button and copy the HTTPS address shown there. `git clone` prints a few lines such as `Cloning into 'tempTest'...` and `Receiving objects: 100%`. When it finishes, you have a new folder with the same name as your repo. Move into it with `cd` (for example `cd tempTest`), because every Git command below has to be run from inside the repo folder.

If you see `fatal: repository not found`, double-check the address (copy it again from the **Code** button). If you see `git: command not found`, Git is not installed yet: see the Prerequisites.

## Check your work

Do a quick

`git status`

`git status` describes the state of your repo: which **branch** you are on (a branch is a line of development; every repo starts with one called `main`, and you will learn much more about branches in the next tutorial, *Jupyter notebooks, Git branches and pull requests* (tu02)), whether your copy is ahead of or behind GitHub, and which files have changed. It never changes anything, so you can run it as often as you like. It should say something like

```
On branch main
Your branch is up to date with 'origin/main'.

nothing to commit, working tree clean
```

"Up to date with 'origin/main'" means your local `main` matches the `main` on GitHub, as far as Git knows. If instead you see `fatal: not a git repository`, you are not inside the repo folder: `cd` into it and try again.

## Change an existing file locally and push

Now for the core loop: change a file on your computer, save the change as a commit, and send it to GitHub.

Make a change to your `README.md` file, for example add a sentence about what you hope to learn this semester. Use any plain-text editor\* (`nano` in the terminal, TextEdit in plain-text mode on a Mac, or Notepad on Windows), not a code editor (see the note on text files and the note on `nano` below). Just make sure it stays a plain text file, and save it.

Do a `git status` again. The output should now include `modified:   README.md` (usually in red), under the heading `Changes not staged for commit`. Git has noticed that the file is different from the last commit, but it has not saved anything yet.

Now make a commit for your changed README file:

`git commit -a -m "added to README"`

Here is what each piece does:

- `git commit` saves a snapshot of your changes in your local repo's history.
- `-a` (for **a**ll) automatically includes every file Git is *already tracking* that you have modified, so you don't have to `git add` them first. It does **not** include brand-new files; you will see why that matters in the next section.
- `-m "added to README"` gives the commit its **m**essage. Write messages that will make sense to you in six months, such as "Add hypothesis to README", not "stuff".

Git replies with a short summary such as `[main 3f2a1b9] added to README` and `1 file changed, 1 insertion(+)`. The string of letters and numbers (`3f2a1b9` here; yours will be different) is the commit's ID. If you forget `-m`, Git opens a text editor and asks for a message; see the note about `vi` at the end if you land somewhere confusing.

Do another `git status`. It should tell you that your branch is ahead of 'origin/main' by 1 commit. That means there is one commit, the change you just made, in your local repo that isn't on GitHub yet. It will also suggest you do a `git push`.

So let's get `origin/main` up to date by doing the suggested push:

`git push origin`

`git push` sends your new commits from your computer to the remote, here `origin`, your repo on GitHub. It prints a few lines ending with something like `main -> main`.

**The first time you push, GitHub asks you to prove who you are.** GitHub no longer accepts your account password in the terminal. Depending on your setup:

- On **Windows**, Git for Windows usually opens a browser window where you sign in to GitHub once; after that it remembers you.
- On a **Mac**, if you are asked for a username and password, the "password" must be a **personal access token** that you create on GitHub (Settings → Developer settings → Personal access tokens), not your normal password. Alternatively, if you have the GitHub command-line tool installed, `gh auth login` sets everything up for you.
- If you see `Authentication failed` or `Permission denied`, this is the step that needs fixing, not your commit. Ask us and we will get you set up; it only has to be done once per computer.

Now go to the remote copy of your repo on GitHub (refresh the browser tab if it's already open). Your `README.md` file should reflect the changes you made! Click the clock icon labelled **commits** near the top of the file list to see your commit message in the history.

What you just did, edit → commit → push, is our basic workflow for editing files and using GitHub as a backup service. If anything were to happen to your laptop, all would not be lost, because all of your work (including the history of changes) is safely stored on GitHub's servers and can be accessed from any computer.

**Check your understanding:** after `git commit` but before `git push`, if your laptop fell into a lake, would GitHub have your README change? In one sentence each, what does a commit do, and what does a push do?

## Add a new file locally and push

Changing files Git already knows about is one thing. What about a brand-new file?

Create a new file in your repo folder called `fortytwo.py` containing the Python code

```
ans = 42
print(f"{ans} is the answer!")
```

(and save it, of course). You can make it in any plain text editor, or in the terminal with `nano fortytwo.py` (Mac, Linux, Git Bash). If you are curious, you can run it with `python fortytwo.py` and see `42 is the answer!`.

Can we do a `git push origin` right now and update our GitHub repo?

No, we can't. Git does not automatically keep track of new files: you have to tell it that you want to **track** the new file by **adding** it. Do a quick `git status` to confirm this: `fortytwo.py` appears under `Untracked files`, which means Git sees it but is ignoring it.

Let's add the file to our repo:

`git add fortytwo.py`

`git add` puts the file in the **staging area**: the list of changes that will go into your next commit. It prints nothing when it works.

Do another quick `git status` to see what's up. Now `fortytwo.py` is listed under `Changes to be committed` as a `new file` (usually in green). There is absolutely no harm in doing quick status checks a *lot*!

Now we can commit, and then push up to the GitHub repo:

`git commit -a -m "Adding a short Python program"`

(The `-a` is not needed here, because the file is already staged, but it does no harm.)

**Check your understanding:** suppose you edit `README.md` *and* create a new file `notes.txt`, then run only `git commit -a -m "update"` (no `git add`). Which of the two changes is in the commit? What will `git status` show about `notes.txt` afterwards?

(Optional) `git status`: it should say you are ahead of 'origin/main' by 1 commit.

`git push origin`

Now you can go to GitHub, refresh your browser tab, and see that our little Python program has been added to the GitHub repo!

So the full recipe for a new file is **add → commit → push**. For a file Git already tracks, `commit -a` takes care of the adding for you.

## A brief aside about text files

Many of the files we deal with as coders and data scientists are **plain text** files: files that contain nothing but characters, with no hidden formatting such as fonts, colours or embedded images.

You might think that all plain text files end with a `.txt` extension. Some do, but the `.txt` extension is merely a way to tell both the computer and computer users that "this is *just* a file containing plain text, nothing more".

In reality, many of the files we deal with are plain text files too. This tutorial, `tu01_re_GitGitHub_PreClass.md`, is a plain text file. It has the `.md` extension to tell you, other people, the operating system and other applications that the text inside is written in **Markdown**, a simple way of marking headings, bold text and lists with symbols like `#` and `**`, and can be treated as such. Same with `.py` files, `.R` files, `.csv` data files, and so on: these are all plain text files, and the extension tells the world that they contain Python code, R code or comma-separated data.

The nice thing about plain text files is that you can edit them in ***anything***: from a terminal-based editor like `nano` or `vi`, to bare-bones graphical editors like CotEditor or TextEdit (Mac) or Notepad (Windows), to Microsoft Word or Google Docs. If you use something like the last two, however, make sure you save the file as ***plain text***, not `.docx` or another word-processor format! (TextEdit on a Mac also starts in "rich text" mode; choose **Format → Make Plain Text** first.)

**Check your understanding:** which of these are plain text files: `thesis.docx`, `analysis.py`, `reaction_times.csv`, `README.md`, `poster.png`? How could you check one you are not sure about?

This is also why Git works so well with code: because the files are plain text, Git can show you exactly which lines changed between two versions.

## Change a file on GitHub and fetch

So far, changes have flowed *up*, from your computer to GitHub. Now let's go the other way. This happens all the time in real projects: a teammate pushes a change, or you edit a file on GitHub from another computer, and your laptop needs to catch up.

On your repo's GitHub page, create a new file using **Add file → Create new file**. In this example, the new file is called `fileOnGitHub.py` and contains the code `print("I'm a new file created on GitHub!")`, but you can do whatever you wish. Click **Commit changes** to save it.

Your local copy does not know about this new commit yet. Let's fetch the changes from the terminal (inside your repo folder) with

`git fetch`

`git fetch` downloads any new commits from GitHub and stores them in Git's records of the remote (called `origin/main`), but it does **not** touch your actual files. That is why fetch is the safe way to get changes from GitHub: you can look before you leap. You can confirm that your files are unchanged with an `ls`: `fileOnGitHub.py` is not there yet.

Unfortunately, the output of fetch isn't particularly helpful (a few lines such as `main -> origin/main`, or nothing at all). But we can see what has changed by looking at the **log**, the list of commits, like this:

`git log --oneline origin`

`git log` lists commits, newest first. The `--oneline` option just keeps the output mercifully short (one line per commit: the short ID and the message), and `origin` asks for the history of the GitHub copy rather than your local one. If you look at the top line of the log, you can see the commit that created the new file on GitHub. In our example:

```
(base) $ git log --oneline origin                                         20:45
2e89271 (origin/main, origin/HEAD) Create fileOnGitHub.py
```

(The `(base) $` part and the time are just part of the prompt in this example; you type only what comes after the `$`. Your commit ID will be different, and you will also see your earlier commits listed below this line. If the log fills the screen and shows a `:` at the bottom, press `q` to get your prompt back.)

That looks good: nothing looks like it's going to destroy the local repo, so let's incorporate, or **merge**, the changes!

`git merge origin`

`git merge` combines the fetched commits into your current local branch, which updates your actual files. It prints something like `Fast-forward` and `fileOnGitHub.py | 1 +`. ("Fast-forward" means your local branch simply moved ahead to match GitHub, with nothing to reconcile.)

Voilà! Now you have the new file (again, you can confirm this with an `ls`), and your local repo is in sync with the `origin` version on GitHub! Run `git status` to see `Your branch is up to date with 'origin/main'`.

**Check your understanding:** right after `git fetch`, but before `git merge`, would `ls` show `fileOnGitHub.py`? Would `git log --oneline origin` show the commit that created it? What does that tell you about where `fetch` puts the new commits?

## Change a file on GitHub and pull

Using `git fetch` and then `git merge` is considered the safe way to update your local repo with changes made to the origin (the GitHub repo), because you get to inspect the changes in between. `git pull origin` does both steps at once: it fetches and immediately merges. That makes it the quick but slightly "dangerous" way to sync your local repo with the version on GitHub, to be used when you are ***absolutely sure*** that the version on GitHub is what you want. It doesn't stop to show you anything first; it just incorporates any changes on the origin into your local branch.

To see this, create another new file on the GitHub version of your repo, just like you did above. (In this example, the file is called `yetAnotherFileOnGitHub.py`.)

Once you've created another new file, go back to your terminal and type

`git pull origin`

The output looks like a fetch followed by a merge (`Fast-forward`, then the name of the new file). After that, do an `ls`, and you'll see that your new file has been immediately added to your local repo!

Many people (including your instructors) fall into the habit of using `git pull origin` a lot because it's quick and easy. Just always be aware that it incorporates all the changes made on the origin into your local repo without asking.

**What if pull or merge complains?** If you have uncommitted changes to the same file that GitHub changed, Git refuses with a message like `Your local changes would be overwritten by merge`. That is Git protecting your work: commit your changes first (`git commit -a -m "..."`), then pull again. If Git ever reports a **conflict** (both sides changed the same lines), don't panic and ask us; you will learn to resolve conflicts later in the semester.

**Try it:** edit `README.md` on GitHub *and* edit a *different* file on your computer. Commit your local change, then run `git pull origin` followed by `git push origin`. Can you explain, using `git status` and `git log --oneline`, what happened at each step? (If the pull stops with a message about `divergent branches` and how to reconcile them, run `git config --global pull.rebase false` once and pull again. If Git then opens an editor for a merge message, just keep the message it wrote: in `nano` press `control-X`; in `vi` press `esc`, type `:wq` and press return.)

---

## Summary

In Part 1 you found your way around the file system with `pwd`, `cd`, `ls` and `find`, from your home directory up to the root, and found where commands such as `date` and `cal`, and Python itself, live.

In Part 2 you practised the basic Git workflow used to back up your projects to GitHub:

| You want to… | Commands |
|---|---|
| Get a copy of a GitHub repo | `git clone <address>` |
| See what's going on | `git status` (often!) |
| Save changes to files Git already tracks | `git commit -a -m "message"` |
| Save a brand-new file | `git add <file>`, then `git commit -m "message"` |
| Send your commits to GitHub | `git push origin` |
| Look at GitHub's changes before using them | `git fetch`, `git log --oneline origin`, then `git merge origin` |
| Bring GitHub's changes in all at once | `git pull origin` |

This gives you not only a backup in case anything should happen to your computer, but also access to the current version of your project from any computer with an internet connection.

### Common mistakes to avoid

- **Running Git commands outside the repo folder.** `fatal: not a git repository` means "`cd` into your repo first".
- **Forgetting to `git add` a new file.** `commit -a` only picks up files Git already tracks. If a file never shows up on GitHub, check `git status` for `Untracked files`.
- **Committing but not pushing.** A commit lives only on your computer until you `git push`.
- **Saving code from Word or Google Docs as `.docx`.** Code and Markdown must be saved as plain text.
- **Pulling with uncommitted changes.** Commit first, then pull.

### Coming up next

In the next tutorial, *Jupyter notebooks, Git branches and pull requests* (tu02), you will refresh Jupyter notebooks and learn **branches** and **pull requests**: a way to try out changes safely without touching `main`, and to propose changes to a teammate's repository so they can review them before they are merged. That is exactly how your group will work together on its project, and it builds directly on the clone, commit, push and pull cycle you practised here.

> [!NOTE]
>
> \* **About text editors in the terminal.** Macs and most versions of Linux come with a terminal-based text editor called "nano" (Git Bash on Windows includes it too). It is easy to use and great for quick, simple edits.
>
> To edit an existing file using nano, just type `nano <existing filename>` at the terminal. To create a new file and edit it, type `touch <new filename>` to create the empty file, and then `nano <new filename>` to edit it. (Typing `nano <new filename>` directly also works.) The shortcuts are listed at the bottom of the nano screen, where `^` means the control key: `control-O` then return saves, and `control-X` exits.
>
> There is also a long-running, famous and ubiquitous text editor called "vi", which has evolved into "vim", that you should at least know about if you want data science street cred. Type `vi` or `vim` at the terminal to get started. Git sometimes opens vi for you (for example if you forget `-m` in a commit). If you find yourself stuck in it, press `esc`, type `:q!` and press return to leave without saving.

---

## What to turn in

Submit on Canvas:

1. The link to your new GitHub repository. It should show your edited `README.md`, `fortytwo.py`, and the two files you created on GitHub.
2. The full paths where you found `date`, `cal` and `ipython` (for example, the kind of path `find` prints, starting with `/`). If one of them does not exist on your computer, say so.
