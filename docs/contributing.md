# Contributing <!-- omit in toc -->
This document is for anyone considering opening a discussion, issue, or pull request, whether you're a first-time user reporting something broken or an experienced developer submitting code.

## Table of Contents <!-- omit in toc -->
- [Workflow](#workflow)
- [Quick guide](#quick-guide)
  - [I would like to contribute code](#i-would-like-to-contribute-code)
  - [Something is not working](#something-is-not-working)
  - [I have an idea or feature request](#i-have-an-idea-or-feature-request)
  - [I have implemented something and want to submit it](#i-have-implemented-something-and-want-to-submit-it)
  - [I need help setting up the project](#i-need-help-setting-up-the-project)
- [Policies and Conventions](#policies-and-conventions)
  - [Issues are actionable](#issues-are-actionable)
  - [Pull Requests Implement an Issue](#pull-requests-implement-an-issue)
  - [Working in the Codebase](#working-in-the-codebase)
  - [Using AI When Contributing](#using-ai-when-contributing)

## Workflow
***TL;DR: Discussions > Issues > Pull Requests***

To differenciate spaces of discussion, we separate the process in three separate sections:
- **Discussions** are here to propose ideas, ask questions, and figure out what is worth implementing. If you have a question, want to propose a new feature, or want to discuss an existing issue, open a discussion.
- **Issues** are opened when the scope of a change is clearly defined and actionable. If you have a bug to report, or want to implement a feature that has already been discussed, open an issue. All open issues are tracked in the [CosmoTools project board](https://github.com/users/SBouchard01/projects/4).
- **Pull Requests** are opened when you have implemented a change and want to submit it for review.

::: {warning}
While we recommend to follow this workflow to ensure the quality of contributions, the low-contributor nature of this project means that we will not enforce it. Some issues can be opened without discussions, some pull requests can not link an existing issue.

**However**, maintainers reserve the right to close issues or pull requests that do not follow this workflow, and to ask contributors to open a discussion first before submitting an issue or pull request.
:::

## Quick guide
### I would like to contribute code
All issues in the repository are [actionable](#issues-are-actionable), and can be a good place to start contributing.
Issues that are especially friendly to newcomers are tagged [`good first issue`](https://github.com/SBouchard01/cosmotools/labels/good%20first%20issue).

### Something is not working
First, search [existing issues](https://github.com/SBouchard01/cosmotools/issues) and [discussions](https://github.com/SBouchard01/cosmotools/discussions) to see if your problem has already been reported.
If you can't find anything, please open a [Bug Report Issue](https://github.com/SBouchard01/cosmotools/issues/new?template=bug_report.yml) and fill in the template completely.

::: {note}
Only comment on a discussion if you have something useful to add. You can use the "upvote" button to show support for a discussion without adding noise (e.g. email notifications).
:::

### I have an idea or feature request
Search first, as someone may have already suggested it. If not, open a discussion in [Feature Requests & Ideas](https://github.com/SBouchard01/cosmotools/discussions/categories/feature-requests-ideas).

### I have implemented something and want to submit it
Feel free to open a [Pull Request](https://github.com/SBouchard01/cosmotools/pulls). If your change is large or complex, please open a discussion first to get feedback before you start coding.

### I need help setting up the project
Open a discussion in [Q&A discussion](https://github.com/SBouchard01/cosmotools/discussions/categories/q-a).


## Policies and Conventions
### Issues are actionable
The issues section is for actionable items. No discussions, questions or feature requests should be opened as issues. If you have a question or want to discuss something, please use the discussions section instead.

**This means every open issue is ready to be worked on.**

### Pull Requests Implement an Issue
We *recommend* that pull requests reference an opened issue. This ensures that a scope is clearely defined, and that the pull request is implementing something that has been discussed and agreed upon.

::: {tip}
If you are submitting a pull request without an issue, please explain why in the pull request description.
:::

### Working in the Codebase
The technical side of development (environment setup, build commands, testing, branch naming, and commit conventions) lives in [DEVELOPMENT.md](https://github.com/SBouchard01/cosmotools/blob/develop/DEVELOPMENT.md). That's the right starting point once you have an issue to work on.

### Using AI When Contributing
You must understand what you're contributing. Whether that's a bug report, an idea, or a pull request, it should reflect your own thinking and not unreviewed output from a tool.

Please read the [AI Usage Policy](https://github.com/SBouchard01/cosmotools/blob/develop/AI_POLICY.md) before contributing.
