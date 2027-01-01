# Background reading: the terminal, Git and GitHub

*Reading for Tutorial 01: The terminal, Git and GitHub: a warm-up. Optional: this reading is not required, but it will help you understand the material and prepare for the in-class exercise.*

Imagine you are writing a long research paper. As you go, you save different versions of your document, with names like `final_draft_v2_revised_FINAL.docx`. Soon you have so many versions that you lose track of what changed and when, and if you delete a paragraph you later need, it is hard to get it back. Now imagine four people working on that paper at once, emailing files back and forth. This is the problem that **version control** solves, and **Git** is the version control system that most of the world uses today.

This reading gives you the story behind the tools of Tutorial 01: the terminal, Git and GitHub. You do not need to memorize any of it. It is here so that the commands you type in class feel less like magic spells and more like tools with a history and a purpose.

## The terminal: talking to your computer in words

Before there were windows, icons and mice, people used computers by typing commands and reading the computer's replies as text. The **terminal** (also called the command line or the shell) is that same idea, still alive inside every modern computer.

Many of the commands you will use, such as `cd`, `ls`, `pwd` and `find`, come from **Unix**, an operating system first developed at Bell Labs by Ken Thompson and Dennis Ritchie starting in 1969. Unix introduced ideas that are still everywhere: a file system shaped like an upside-down tree that starts at a single root (`/`), small programs that each do one job well, and the habit of combining those small programs to do bigger jobs. macOS and Linux are both descendants of this Unix tradition, which is why the same commands work on both. On Windows, Git Bash gives you the same Unix-style commands.

Why bother with typing when you could click? Three reasons matter for researchers:

- **Scale.** Clicking through 200 participant folders is slow; one command can search all of them at once.
- **Reproducibility.** A command is a precise written record of what you did. You can save it, share it and run it again next month.
- **Access.** Many research tools (Git, Python, brain-imaging software, the large shared computers that labs use for heavy analyses) are run from the terminal, sometimes with no graphical interface at all.

A few terms come up again and again. A **directory** is a folder. A **path** is the address of a file, such as `/Users/yourname/Documents/thesis.docx`. Your **home directory** (shortcut `~`) is your own personal folder. A program you can run from the terminal is itself a file stored somewhere on disk, often in a directory called `bin` (short for "binaries"). When you type a command, the terminal looks for it in a list of directories called your **PATH**. Tutorial 01 sends you on an "easter egg hunt" to find where some of these program files live. That hunt is really a lesson in how your computer is organized.

## A brief history of version control

People have tracked versions of computer code since the 1970s. Early tools such as SCCS and RCS tracked changes to single files on a single computer. Later tools such as CVS and Subversion (SVN) kept a project's history on one central server: to save a change or see the history, you had to be connected to that server. These are called **centralized** systems.

In 2005, the community building the Linux operating system lost free access to the commercial version control tool it had been using. Linus Torvalds, who had created Linux in 1991, decided to write his own system, and within a few weeks the first version of **Git** was managing the Linux source code. Torvalds wanted a system that was fast, that could handle thousands of contributors, and that protected the history from accidental or deliberate corruption. Soon after, maintenance of Git passed to Junio Hamano, who has led the project ever since.

Git is **distributed**: every person who copies (clones) a repository gets the *entire* history on their own computer, not just the latest files. You can look at old versions, make commits and create branches while completely offline. If a server disappears, every clone is a full backup. This design is a big reason Git spread from the Linux project to almost every software project in the world, and from there into science.

## How Git thinks: snapshots and commits

Think of Git as a time machine for a project folder. A folder that Git watches is called a **repository** (or **repo**). Git stores its records in a hidden subfolder called `.git`. When you reach a good stopping point, you take a snapshot of your files, called a **commit**. Each commit records:

- what every tracked file looked like at that moment,
- a short **message** you write to describe the change,
- who made it and when,
- a link to the commit that came before it.

Because each commit points to the one before, the commits form a chain: your project's history. Every commit also gets a unique ID, a long string of letters and numbers computed from its contents (you usually see a short version, such as `3f2a1b9`). If anything in the history were changed, the IDs would no longer match, so Git can tell that something is wrong.

Saving a commit is a two-step process, and this trips up many beginners:

1. **Stage** the changes you want with `git add`. The **staging area** is like a box where you place the changes that will go into your next snapshot.
2. **Commit** the staged changes with `git commit -m "a helpful message"`.

Git only tracks files you have told it about. A brand-new file is "untracked" until you `git add` it. The command `git status` tells you, in plain English, which files are changed, which are staged and which are untracked. Run it often: it never changes anything.

Git works best with **plain text** files, such as Python scripts (`.py`), Markdown files (`.md`) and data saved as `.csv`. Because these files contain only characters, Git can show you exactly which lines changed between two versions. A Word document is a compressed bundle of formatting and text, so Git can store it but cannot show you a useful line-by-line comparison.

## GitHub: Git in the cloud

Git runs on your computer. **GitHub** is a website that stores copies of Git repositories online, so you can back up your work, reach it from any computer and share it with others. GitHub was founded in 2008 by Tom Preston-Werner, Chris Wanstrath, PJ Hyett and Scott Chacon, and Microsoft bought it in 2018. Other services, such as GitLab and Bitbucket, do similar jobs; Git itself does not depend on any of them.

Keep the difference clear in your mind: **Git is the program; GitHub is a service that hosts Git repositories.** You can use Git without GitHub, but GitHub is built on Git.

When your computer's copy of a repository is connected to a copy on GitHub, we call your copy **local** and the GitHub copy **remote**. The remote you cloned from gets the nickname `origin`. Information flows in two directions:

- **Up, with `git push`:** your new commits travel from your computer to GitHub.
- **Down, with `git fetch` and `git merge`, or `git pull`:** new commits on GitHub (from a teammate, or from you on another computer) travel to your computer. `git fetch` only downloads the commits so you can look at them; `git merge` then updates your files. `git pull` does both at once.

A useful way to remember it: a commit is like writing an entry in your lab notebook; a push is like photocopying that page into the lab's shared binder. Until you push, the entry exists only on your desk.

## Why researchers use Git and GitHub

Psychology and neuroscience have spent the last decade working hard on **reproducibility**: making sure that other scientists (and your future self) can see exactly how a result was produced. Version control helps in several ways:

- **A complete history.** You can see what your analysis code looked like on the day you made a figure, and why it changed afterwards.
- **A safety net.** If an "improvement" breaks your analysis, you can go back to the last version that worked.
- **Backup.** A pushed repository survives a lost or broken laptop.
- **Sharing.** Many labs publish their analysis code and data on GitHub alongside their papers, so others can check and reuse them. Many widely used research tools, including NumPy, pandas, Matplotlib and Jupyter, which you will use this semester, are developed openly on GitHub.

## More examples to try

These examples use Git entirely on your own computer, in a throwaway folder, so you can experiment without touching any real project. Type them into your terminal (Terminal on a Mac, Git Bash on Windows), one line at a time. Lines starting with `#` are comments: you don't need to type them.

**Example 1: watch the staging area at work.** This makes a practice repository and shows how a file moves from untracked, to staged, to committed.

```bash
# make a practice folder and turn it into a Git repository
mkdir git-practice
cd git-practice
git init
# tell Git who you are, for this practice repository only
git config user.name "Practice Person"
git config user.email "practice@example.com"
# make a plain text file and ask Git what it sees
echo "Participants: 12" > notes.txt
git status            # notes.txt is "Untracked"
git add notes.txt
git status            # notes.txt is now under "Changes to be committed"
git commit -m "Start study notes"
git status            # "nothing to commit, working tree clean"
```

Notice how `git status` changes its answer after each step. This is the same add, then commit, rhythm you use in class.

**Example 2: see exactly what changed.** Git can compare your file with the last commit, line by line.

```bash
echo "Sessions: 2 per participant" >> notes.txt
git diff              # lines starting with + were added
git commit -a -m "Add number of sessions"
git log --oneline     # two commits, newest first
```

`>>` adds a line to the end of a file (a single `>` would replace the whole file). `git diff` shows the new line with a `+` in front of it. Because `notes.txt` is already tracked, `commit -a` stages and commits it in one step.

**Example 3: look back in time.** You can print a file as it was in an earlier commit without changing anything.

```bash
git show HEAD~1:notes.txt   # the file one commit ago
cat notes.txt               # the file as it is now
```

`HEAD` means "the commit I am on now", and `HEAD~1` means "one commit before that". When you are finished experimenting, you can leave the folder with `cd ..` and delete the whole practice folder (in Finder or File Explorer, for example). Nothing else on your computer is affected.

## Getting ready for the in-class exercise

The in-class exercise for Tutorial 01 is a setup check. You use the terminal to look around your computer, connect conda to your terminal, create the course's Python environment, download the course files from Canvas into a folder called `FDS2` and unzip the datasets there, and check your own repository (the one you made in the tutorial) with `git status`. You take a screenshot after each step and hand them all in as one PDF. Here is the background that makes those steps make sense.

**Pick the right terminal.** On a Mac, use the **Terminal** app; on Linux, any terminal. On Windows, use **Git Bash**, which is installed with Git for Windows. Windows has other text windows too (the Command Prompt, PowerShell and the Anaconda Prompt), but they speak different command languages: `pwd` and `ls` behave differently or not at all, and options such as `mkdir -p` are not understood. Git Bash speaks the same language (called **bash**) as Mac and Linux terminals, so every command in this course works the same way for everyone.

**Know where you are.** Almost every terminal problem in this class comes from being in the wrong directory. Make `pwd` a reflex before you unzip files, run `git clone` or any Git command. Paths work like addresses: a path that starts with `/` begins at the root of the file system, a path that starts with `~` begins at your home directory, and a path with neither begins where you are now. `..` means "one level up". For example, this makes a folder for a different project and moves into it:

```bash
cd ~/Documents
mkdir -p PsychLab
cd PsychLab
pwd
```

`mkdir -p` makes the folder only if it is not there already (without `-p`, it complains when the folder exists), and `pwd` confirms where you ended up.

**What `conda init` does.** A terminal does not automatically know where programs live: it searches a list of folders called the **PATH**. Running `conda init` once adds a few lines to the start-up file of your shell (the program that reads your commands), so that every new terminal window can find `conda` and use `conda activate`. That is why you have to close the terminal and open a new one afterwards: the start-up file is only read when a terminal opens. The shell's name matters: Git Bash and most Linux terminals run **bash**, and the Mac Terminal runs **zsh**, so the command is `conda init bash` or `conda init zsh`. On Windows, Git Bash cannot find conda until this is done, which is why you run `conda init bash` from the Anaconda Prompt, which already knows where conda is.

**What an environment is.** A conda **environment** is a separate folder with its own Python and its own set of libraries. A recipe file (by convention `environment.yml`) lists what goes in it, and `conda env create -f <file>` builds it. Here is a tiny recipe for an imaginary lab project:

```yaml
name: memorylab
channels:
  - conda-forge
dependencies:
  - python=3.12
  - pandas
```

`conda env create -f memorylab.yml` would build an environment called `memorylab`; `conda activate memorylab` switches it on (the prompt then starts with `(memorylab)`), and `conda deactivate` switches it off again. `conda env list` shows every environment on your computer, with a `*` next to the active one. Creating an environment downloads many files, so it can take several minutes: start it early and let it run.

**Cloning a repository you do not own.** `git clone <address>` works for any public repository, not only your own: you get a full copy, with its history, in a new folder named after the repository. You can read and run everything in it. (You could not push changes back to someone else's repository unless they give you access; that is what pull requests, in Tutorial 02, are for.)

**Read `git status` carefully.** Its first line names the branch you are on. A repository can have many branches, and the one you land on after cloning is the repository's **default branch**, which its owner chooses; it is not always called `main`. The next lines tell you whether your copy matches GitHub's and whether any files have changed. For example, in a repository whose default branch is called `analysis`, a fresh clone says:

```
On branch analysis
Your branch is up to date with 'origin/analysis'.

nothing to commit, working tree clean
```

**Screenshots that tell the story.** A good screenshot of a terminal shows both the command you typed and everything the terminal printed in reply, so that someone else can see exactly what happened. Take each one right after the step it belongs to, and put them in order in one document before you save it as a PDF.

**Common mistakes to watch for:**

- Typing the commands in the Anaconda Prompt or PowerShell on Windows instead of Git Bash.
- Forgetting to close and reopen the terminal after `conda init`.
- Running `conda env create` from a folder that does not contain `environment.yml` (check with `ls` first).
- Forgetting `conda activate` in a new terminal window: each new window starts outside the environment.
- Cloning a repository inside another repository. Clone from a general folder.

## Key ideas

- The terminal lets you control your computer with precise, repeatable text commands; many of them come from Unix (1969 onwards).
- Git, created by Linus Torvalds in 2005, is a distributed version control system: every clone holds the full history.
- A commit is a labelled snapshot of your project. Changes are staged with `git add` and saved with `git commit`.
- GitHub (founded 2008) hosts Git repositories online. Git is the tool; GitHub is a service built on it.
- Push sends commits up; fetch, merge and pull bring them down. `git status` is always safe and always helpful.
- Version control supports reproducible, shareable research.

## Further reading

- Pro Git, a free book by Scott Chacon and Ben Straub, especially chapter 1 on the history and basics of Git: <https://git-scm.com/book/en/v2>
- The official Git documentation: <https://git-scm.com/doc>
- GitHub's getting started guide: <https://docs.github.com/en/get-started>
- The Unix Shell, a free beginner lesson from Software Carpentry: <https://swcarpentry.github.io/shell-novice/>
- The course reference sheets: [Git commands](../reference/GitCommands.md) and [Git glossary](../reference/GitGlossary.md)
