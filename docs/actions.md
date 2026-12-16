# GitHub Actions workflow
Several workflows are included in the `.github/workflows/` directory.

## Pull request validation
The `ci-validate.yaml` workflow runs on pull requests to the `develop` branch. It runs the following checks:
- Linting and formatting with `ruff`
- Type checking with `ty`
- Test suite with `pytest` and coverage reporting
- CRAP score check with `crap4py`

Pull requests also trigger the `semantic-pr-title.yaml` workflow, which checks that the pull request title follows the Conventional Commits format.

On each pull request with passing tests, the `test-comment.yaml` workflow posts a comment with the test coverage report.

::: {note}
The `test-comment.yaml` workflow is triggered by successuful runs of the `ci-validate.yaml` workflow, which runs the test suite and generates the coverage report. The `test-comment.yaml` workflow downloads the coverage report artifact and posts a comment on the pull request with the coverage information.
As this requires an elevated permission level, the `test-comment.yaml` workflow is isolated in a separate workflow with the `pull-requests: write` permission.
:::

### Mutation testing
The `mutation-testing.yaml` workflow runs the mutation testing tool `mutmut` on the codebase. As mutation testing can become expensive, it is only triggered manually from the Actions tab in GitHub. The workflow runs `mutmut` on the codebase, and generates a report of the mutation testing results.

::: {tip}
The `mutmut` tool is part of the `dev` extras, allowing it to be run locally with:
```bash
mutmut run # Execute mutation testing on the codebase
mutmut browse # Explore the mutation testing results in terminal
```
:::

## Release workflow
The `release-main.yaml` workflow runs on push to the `main` branch. It generates a draft release with the new version number and release notes (`changelog.yaml`). The draft notes can then be reviewed and published manually with a new tag.

The `release-main.yaml` workflow also triggers the `badges.yaml` workflow, which generate badges for the README file.

## How to publish a release
To trigger the release workflow, promote the `develop` branch to `main` using the following command (assuming all branches are up to date with `origin`):
```bash
git checkout main
git merge --ff-only develop
git push origin main
```
This will bring the HEAD of the `main` branch to the same commit as the `develop` branch (as linear histories are enforced), which will trigger the release workflow. The workflow will create a draft release with the new version number and release notes.

The draft notes can then be reviewed and published manually.

::: {note}
The bumping of the version number is done automatically by git-cliff, with breaking changes bumping the major version, new features bumping the minor version, and bug fixes bumping the patch version. The release notes are generated from the commit messages, which must follow the [Conventional Commits](https://www.conventionalcommits.org/en/v1.0.0/) specification.
:::
