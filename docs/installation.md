# Installation

## Overview
The `cosmotools` package is designed to be an independent addition to your Python environment, and is built using a minimal set of dependencies. However, some of its modules may rely on additional packages that are not included in the base installation. These dependencies are optional and must be installed separately (see [optional dependencies](#optional-dependencies) below).

In its current version, `cosmotools` is a pure Python package and does not require any compilation (note that this might change in future versions).

::: {caution}
**Mind the dependencies!** When installing the package in a pre-existing Python environment, you might encounter some dependency conflicts. To avoid this, it is recommended to install `cosmotools` in a clean virtual environment. See [Package managers: `pip`, `conda`, and `uv`](#package-managers-pip-conda-and-uv) for more information.
:::

## Install from PyPI
To install the latest stable release of `cosmotools` from PyPI, run the following command in your terminal:
```bash
pip install cosmotools
```

## Install from source
To install `cosmotools` from source, clone the repository and install it using pip:
```bash
git clone https://github.com/SBouchard01/cosmotools.git
cd cosmotools
pip install -e .
```

::: {note}
The `-e` flag installs the package in "editable" mode, allowing you to make changes to the source code and have them reflected in your Python environment without needing to reinstall the package.
:::

## Optional Dependencies
The package comes with several sets of extra optional dependencies that can be installed to enable additional functionalities (or get extra packages for some environments). Current extra groups include:
- `dev`: for setting the development environment (see [DEVELOPMENT.md](https://github.com/SBouchard01/cosmotools/blob/develop/DEVELOPMENT.md) for more information)
- `docs`: for building the documentation

## Package managers: `pip`, `conda`, and `uv`
As the package is published to PyPI, it can always be installed using `pip`, regardless of the package manager used.
We curently do not publish this package on Anaconda, but it can always be installed in an existing conda environment using `pip`. However, we recommend using `uv` to manage your Python environments, as it is a lightweight and fast tool that can create isolated environments with minimal overhead. See [uv](https://docs.astral.sh/uv) for more information.

::: {note}
While `uv` is a great tool for managing Python environments, it has some [existing drawbacks](https://pydevtools.com/handbook/explanation/how-do-uv-and-conda-compare/). While we recommend using it, future versions of this package might deprecate its use if we cannot figure out a way to make it work with some of the dependencies or installation build steps.
:::

## Operating system compatibility
As a pure Python package, `cosmotools` is compatible with any operating system that supports Python.

> *Future optional dependencies or versions/features may have specific OS requirements. Please refer to the documentation of those dependencies for more information.*

::: {note}
In any version, the package should be compatible with any Linux distribution as it is the most common OS used in scientific computing, HPC facilities (and incidentally what we run the test suite on).
:::

--------

**If you encounter any issues during installation, please let us know in the [Q&A discussion page](https://github.com/SBouchard01/cosmotools/discussions/categories/q-a).**
