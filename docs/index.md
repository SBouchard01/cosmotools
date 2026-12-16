# Python template repository

This project is a GitHub repository template for Python projects, with a focus on code quality, testing, and continuous integration. It includes a pre-configured GitHub Actions workflow for running tests and generating coverage reports.

This project is built with the following conventions and tools in mind:
- [Git Flow](https://nvie.com/posts/a-successful-git-branching-model/)
- [pre-commit](https://pre-commit.com/) for checking commits before pushing to the repository
- [Semantic versioning](https://semver.org/)
- [Conventional Commits](https://www.conventionalcommits.org/)
- [git-cliff](https://git-cliff.org/) for generating changelogs
- [Ruff](https://docs.astral.sh/ruff/) for linting and formatting
- [ty](https://docs.astral.sh/ty/) for type checking
- [pytest](https://docs.pytest.org/en/stable/) for testing and coverage reporting
- [Sphinx](https://www.sphinx-doc.org/en/master/) for documentation

## References and credits
This template was inspired from the [Scientific Software Development](https://sfarrens.github.io/presentations/scientific_software_development/#/) course from Samuel Farrens ([@sfarrens](https://github.com/sfarrens)).

I was introduced to Ruff and Ty - from which the idea of this template came from - by Jean-Marc Colley ([@luckyjim](https://github.com/luckyjim)).

Several workflows (including the release template), github issue/PR templates and AI policy are inspired from the [Grimmory](https://github.com/grimmory-tools/grimmory) project.

Mutation testing, and CRAP score are inspired from Uncle Bob's ([@unclebob](https://github.com/unclebob)) [ub-mode](https://github.com/unclebob/ub-mode) Claude skill.

# Contents

```{toctree}
:maxdepth: 2
:caption: Template informations

use
```

```{toctree}
:maxdepth: 2
:caption: Template structure

python
git
actions
docs
ai
```

<!-- Hidden TOC -->
```{toctree}
:hidden:
:maxdepth: 2

todo
```
