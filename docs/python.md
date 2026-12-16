# Python package structure
The main code for the package is located in the `src/` directory, while unit tests are located in the `tests/` directory. Documentation is located in the `docs/` directory.

The `pyproject.toml` file contains configuration for the project, with `setuptools` as the build backend, `pytest` for testing, `ty` for type checking, and `ruff` for linting and formatting. The `dev` extras include testing dependencies such as `pytest`, `pytest-cov`, `ruff`, and `ty`.

The documentation is built using Sphinx, with the `sphinx-book-theme` and `myst_nb` extensions for enhanced functionality. Those dependencies are included in the `docs` extras.

The project can be installed from source using
```bash
git clone https://github.com/<user>/<package-name>.git
cd <package-name>
pip install .
```

## Building choices
This project uses `setuptools` as the build backend, as `uv_build` (which is also compatible with this template) is not yet compatible with dynamic versioning from the VCS (git tags).

Pure Python projects can be installed with the `uv` package manager, but projects with non-Python binary dependencies (e.g., C/C++ libraries) may require a more complex build system. To allow these projects to build without having to change the CI/CD pipelines, we build the project with `pip` in those workflows (mainly testing and publishing).
