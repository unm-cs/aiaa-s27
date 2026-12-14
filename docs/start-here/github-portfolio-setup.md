---
title: "GitHub and your course repository"
description: "What GitHub is for in CS 491 / CS 591: creating an account, keeping your email private, creating your course repository from the course template, turning in homework on GitHub and in Canvas, what never to commit, and the team project template."
type: Tutorial
tags: [course, student-facing, tutorial, github, course-repository, homework, canvas, privacy]
time_estimate: "10 minutes"
status: stable
generated:
  by: "claude/fable-5-2"
  at: "2026-12-13T00:00:00Z"
sources:
  - id: canvas-syllabus
    resource: "https://canvas.unm.edu/courses/78449"
    title: "CS 491 / CS 591 AI Automation and Agents, Spring 2027: the syllabus of record in UNM Canvas (not public; UNM sign-in required; the CS 591 course is canvas.unm.edu/courses/78448)"
    author: "Tyson Swetnam"
  - id: portfolio-template
    resource: "https://github.com/unm-cs/aiaa-s27-portfolio"
    title: "Course portfolio template: README (first-day setup, the both-places homework rule, what never to commit, privacy)"
    author: "team:unm-cs"
  - id: team-project-template
    resource: "https://github.com/unm-cs/aiaa-s27-team-project"
    title: "Team project template: README (first-day checklist for the lead, team table)"
    author: "team:unm-cs"
  - id: wiki-v2
    resource: "https://github.com/UA-AI2S/AI-Automation-and-Agents-v2/wiki/Github-Portfolio-Tutorial"
    title: "AI Automation and Agents v2 wiki: Github-Portfolio-Tutorial (username advice, two-factor authentication, reference links)"
    author: "Carlos Lizárraga-Celaya"
    last_modified: "2026-09-02T15:29:12-07:00"
---

# GitHub and your course repository

In CS 491 and CS 591 you do your homework in the open, on GitHub. This page
says what GitHub is for in this course, how to get ready in week 1, and what
must stay out of a public repository. The setup steps themselves are in the
README of the course template, so this page does not repeat them.

## What GitHub is for in this course

- **Your course repository.** It is your own copy of the course portfolio
  template, on your own GitHub account. It holds every homework you do, and
  it publishes your course website with GitHub Pages. It is public.
- **Your group's project repository.** The midterm project and the final
  project are each delivered as a GitHub repository built on real datasets.
- **Each other's work.** Because homework is open, you can read your
  classmates' repositories and they can read yours.

Your grades and the feedback on your work are not on GitHub. They are in
Canvas.

## Create a GitHub account

If you already have a GitHub account, you can use it. If you do not, follow
[GitHub's guide to creating an account](https://docs.github.com/en/account-and-profile/how-tos/account-management/creating-an-account-on-github){target=_blank}.
A free account is enough.

!!! note "Choose your username with care"

    Your username appears in the address of your repository and of your
    course website, and classmates credit you by it. It does not have to be
    your name. Avoid a username tied to your current institution, in case
    you change affiliations.

!!! tip "Turn on two-factor authentication"

    Go to **Settings → Password and authentication → Two-factor
    authentication** and follow the prompts, or read
    [GitHub's guide to two-factor authentication](https://docs.github.com/en/authentication/securing-your-account-with-two-factor-authentication-2fa/configuring-two-factor-authentication){target=_blank}.

## Keep your email address private

Every commit records an author name and an email address, and both are
public. Do this before your first commit:

1. Sign in to GitHub. In the upper right corner of any page, select your
   profile picture, then **Settings**.
2. In the sidebar, select **Emails**.
3. Select **Keep my email addresses private**.

GitHub then puts a no-reply address in the commits you make in the browser.
If you use Git on your own computer, run `git config user.email` to see the
address Git will publish, and follow
[GitHub's page on setting your commit email address](https://docs.github.com/en/account-and-profile/how-tos/email-preferences/setting-your-commit-email-address){target=_blank}
to use the no-reply address there too.

## Create your course repository from the template

In week 1 you create your course repository from the
[course portfolio template](https://github.com/unm-cs/aiaa-s27-portfolio){target=_blank},
on your own GitHub account. The template's README has the setup steps: making
your copy, turning on GitHub Pages, editing your first page and finding the
address of your site. Follow the README. Do not build the repository by hand.

When your site is published, turn in the address of your repository and the
address of your website through the week 1 Canvas assignment.

!!! warning "Your repository and your website are public"

    Anyone on the internet can read them, under your GitHub username, and
    the history keeps earlier versions of every file. Share only what you
    choose to share about yourself. If you have a concern about your work
    being public under your name, talk with the instructor before you create
    the repository.

The template has a page for a weekly learning log. The learning log is
optional.

## Homework goes in two places

Every homework has two steps, and both are required:

1. **Commit it to your course repository** and push it, so that it appears on
   GitHub.
2. **Turn it in through its Canvas assignment.** Upload the work in the form
   the assignment asks for, and include the link to the commit or folder in
   your repository.

Homework that is only on GitHub, or only in Canvas, is not turned in. The
Canvas copy is the graded one. Module quizzes are the exception: you take
them in Canvas only.

Two more rules apply to every homework. Every homework you turn in carries a
short AI-use note; module quizzes do not need one. When you refer to a
classmate's homework while you do your own, credit them, and in the public
copy use their GitHub username instead of their name.
[How this course works](how-this-course-works.md) explains both rules, and
the Canvas syllabus governs.

## What never to commit

Your repository is public, and Git keeps every version of every file. Never
commit:

- **API keys, tokens and passwords**, including `.env` files and notebook
  cells or outputs that show a key.
  [Labs, notebooks, and API keys](labs-and-notebooks.md) explains how to
  keep a key out of a notebook.
- **Restricted data**: student records, health data, export-controlled data
  and any other confidential data.
- **Partner data** that your partner has not permitted you to publish.
- **Quiz content**: quiz questions and quiz answers.
- **A classmate's private information**, or anyone else's.

If you commit a key by mistake, revoke it with the provider that issued it
and create a new one. Deleting the file is not enough, because the key stays
in the history of the repository. If you commit restricted data or partner
data by mistake, tell the instructor right away.

## Your group's project repository

Your group creates its project repository from the
[team project template](https://github.com/unm-cs/aiaa-s27-team-project){target=_blank}.
Its README has a first-day checklist for the group's lead. A project
repository may be private, shared only with the instructor, your group and
your partner, when the data or the partner requires it. Use only the data
that your partner permits you to use.

[How this course works](how-this-course-works.md) describes the two projects
and the groups.

## Learning Git and GitHub

You can do every setup step in a web browser. Git and GitHub are taught in
class as they are needed. Two references are worth keeping:

- [GitHub's Get started documentation](https://docs.github.com/en/get-started){target=_blank}:
  accounts, repositories and basic Git.
- [Pro Git](https://git-scm.com/book/en/v2){target=_blank}: a free book on
  Git. Chapters 1 to 3 cover what this course needs.

!!! note "Where this page came from"

    An earlier version of this page was a step-by-step tutorial for building
    a portfolio repository by hand, written for the original course. In
    CS 491 and CS 591 the course template replaces those steps.
