from importlib.metadata import version

from packaging.version import Version

import cosmotools


def test_version():
    assert isinstance(cosmotools.__version__, str)
    assert cosmotools.__version__ != "unknown"
    assert cosmotools.__version__ == version("cosmotools")


def test_version_is_pep440():
    Version(cosmotools.__version__)


# NOTE: Can't test the PackageNotFoundError case because the package is installed in the test environment
