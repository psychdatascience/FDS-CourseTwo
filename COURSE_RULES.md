# FDS II course rules: a guide for the teaching team

Welcome, and thank you for helping with Foundations of Psychological Data Science II (PSY 371F)! This page explains how the course material is organized and the rules we follow when we change it, so that everything stays consistent from semester to semester. AI agents that help us follow a stricter, more technical version of the same rules in `CLAUDE.md`.

## The big picture

- **Students learn in a flipped format.** Before each class they work through a **pre-class tutorial**; in class they solve an **in-class exercise**. An optional **reading** for each tutorial gives history, background, extra code examples and help for the exercise.
- **Everything students use is on Canvas:** tutorials, in-class exercises, readings, datasets, videos, submissions and grades. Each file opens at its set time. The material is kept in the repository `psychdatascience/FDS-CourseTwo`, and the Canvas course is built from it. That repository is **public**, but no course material links to it. Please don't share links to the course repositories with students.
- **The other course repositories are private:** solutions (`FDS-solutions`), the syllabus and Canvas builder (`FDS-CourseTwo-syllabus`), videos and data for Canvas (`FDS-CourseTwo-media`), and the autograder (`FDS-autograder`). Because the material repository is public, solutions and student work never go there.

## Protecting students

- Never put student information in any repository or send it to an outside service: names, IDs, emails, submissions, grades, attendance, survey answers. Student work is a FERPA record and stays on Canvas or on our own computers.
- Never mention a student by name in a commit, pull request or comment.
- Solutions live only in `FDS-solutions`.
- Before sharing a class recording, check that no student's face, name or screen is visible.

## Branches: one per semester

- Each semester has its own branch, for example `2027/spring`, in the course repository and in the syllabus repository. **All changes for this semester go to that branch**, through a pull request.
- The current semester's branch is the **default branch** of `FDS-CourseTwo`, so the teaching team lands on the right material.
- Old semester branches are a record of what was taught; we leave them alone. `main` is not the current course.
- **Starting a new semester:** create the new branch from the last one (for example `2028/spring` from `2027/spring`) in both repositories, make it the default in `FDS-CourseTwo` (Settings → General → Default branch), and update the syllabus dates from the official UT calendar.

## How the material is named

- Tutorials are numbered **01 to 25** in the order we teach them, with no gaps.
- Each tutorial has a pre-class file and an in-class exercise with matching names, for example `tu04_re_Numpy_PreClass.ipynb` and `tu04_re_Numpy_InClass.ipynb`. Solutions add `_S`. Readings are in `tutorials/readings/`, for example `tu04_re_Numpy_Reading.md`.
- We say "in-class exercise", not "homework".
- Tutorials 22–24 (autoencoders, recurrent networks, diffusion models) and 25–27 (SQL) are optional self-study.

## What every tutorial and exercise must have, and must not have

- **The rules statement at the top:** no AI tools; Jupyter in the web browser on a local copy of the file (no IDEs such as VS Code or PyCharm, no Colab); nothing else open.
- **No class dates.** Dates change every semester, so they live only in the syllabus and on Canvas.
- **No advice to use AI tools, IDEs or Colab.**
- **In-class exercises fit in under an hour** (about 50 minutes of required work). Extra questions are marked "(optional)" rather than deleted.
- **Autograding-friendly format:** questions titled `### Question N: Title`, answers in cells starting with `# Question N`, answers stored in the variable names the question gives, fixed random seeds, and notebooks that run without internet. The exercise and its solution have the same question headings.

## Deadlines and projects

- Tutorials are due **11:59 pm Monday and Wednesday**, the evening before class. In-class exercises are due **at the end of class**. Late work loses **30% of its score** (score × 0.7) if it comes in within a short window (exercises: by 11:59 pm the same day; tutorials: before class starts; project deliverables: within 24 hours) and gets **0** after that.
- Two group projects (groups of 2–3). Each starts with the group and a **proposal** (at most two pages, using `projects/ProjectProposalTemplate.docx`) approved by the instructor. Each ends with an **APA-style report of at most 10 pages**, the **GitHub repository** and the **PowerPoint slides** of a **10-minute presentation**. Groups also work together outside class.
- All class dates live in one file, `tools/schedule.json`, in the syllabus repository. From it, `tools/build_all.sh` builds the syllabus (Word, web page and student PDF), and `tools/build_canvas.py` builds the Canvas course package with every module and due date. After a change, rebuild both, and the syllabus and Canvas will always agree.

## Grading with the autograder

The autograder runs on our own Macs, and no student data leaves the computer. It suggests feedback but never decides a score: a TA reviews every comment. Optional questions are not graded.

## Writing to each other and to students

Be warm and kind in every pull request, review, comment and message: thank people by name, ask rather than instruct, and never blame anyone for a mistake. A good pull request says what was happening before, what changes, why, what was tested, and what the reviewer needs to do.

Thank you for keeping the course clear and welcoming for everyone!
