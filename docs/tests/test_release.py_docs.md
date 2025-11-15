# Documentation: tests/test_release.py
**File Path:** `tests/test_release.py`
**File Size:** 2611 bytes
**Lines of Code:** 95
**Last Analyzed:** 2025-11-15 12:53:42

---
## Table of Contents
1. [File Metadata](#file-metadata)
2. [Original Source Code](#original-source-code)
3. [High-Level Overview](#high-level-overview)
4. [Detailed Walkthrough](#detailed-walkthrough)
5. [Usage Examples](#usage-examples)
6. [Performance & Security Notes](#performance--security-notes)
7. [Related Files](#related-files)
8. [Testing](#testing)

---
## File Metadata
- **Filename:** `test_release.py`
- **Extension:** `.py`
- **Directory:** `tests`
- **Relative Path:** `tests/test_release.py`
- **Total Lines:** 95
- **Code Lines:** 60
- **Number of Classes:** 0
- **Number of Functions:** 3
- **Has Type Hints:** Yes
- **Has Docstrings:** Yes
- **Has Async Code:** No
- **Is Test File:** Yes

---
## Original Source Code
```py
"""
Tests specific to releasing a version of databento-python.
"""

import operator
import re
from datetime import date

import databento
import pytest
import tomli

from tests import PROJECT_ROOT


CHANGELOG_RELEASE_TITLE = re.compile(r"## (?P<version>\d+\.\d+\.\d+) - (?P<date>.+)\n")


@pytest.fixture(name="changelog")
def fixture_changelog() -> str:
    """
    Fixture for the text of CHANGELOG.md.

    Returns
    -------
    str

    """
    # Arrange, Act, Assert
    with open(PROJECT_ROOT / "CHANGELOG.md") as changelog:
        return changelog.read()


@pytest.fixture(name="pyproject_version")
def fixture_pyproject_version() -> str:
    """
    Fixture for the version text of project.toml.

    Returns
    -------
    str

    """
    # Arrange, Act, Assert
    with open(PROJECT_ROOT / "pyproject.toml", "rb") as pyproject:
        data = tomli.load(pyproject)
    return data["tool"]["poetry"]["version"]


@pytest.mark.release
def test_release_changelog(changelog: str, pyproject_version: str) -> None:
    """
    Test that CHANGELOG.md and pyproject.toml contain correct version
    information.

    This test verifies that:
        - The version in `version.py` matches the latest release note
        - The version in `version.py` matches the version in `pyproject.toml`
        - The versions are unique.
        - The versions are ascending.
        - The release dates are chronological.

    """
    # Arrange, Act
    releases = CHANGELOG_RELEASE_TITLE.findall(changelog)

    try:
        versions = list(map(operator.itemgetter(0), releases))
        version_tuples = [tuple(map(int, v.split("."))) for v in versions]
    except Exception:
        # This could happen if we have an irregular version string.
        raise AssertionError("Failed to parse version from CHANGELOG.md")

    try:
        date_strings = list(map(operator.itemgetter(1), releases))
        dates = list(map(date.fromisoformat, date_strings))
    except Exception:
        # This could happen if we have TBD as the release date.
        raise AssertionError("Failed to parse release date from CHANGELOG.md")

    # Assert
    # Ensure latest version matches `__version__`
    assert databento.__version__ == versions[0]

    # Ensure latest version matches pyproject.toml
    assert databento.__version__ == pyproject_version

    # Ensure versions are unique
    assert len(versions) == len(set(versions))

    # Ensure version is ascending
    assert version_tuples == sorted(version_tuples, reverse=True)

    # Ensure release dates are chronological
    assert dates == sorted(dates, reverse=True)

```

---
## High-Level Overview
### Purpose

This is a **test file** for the databento-python project. It contains unit tests and test fixtures to ensure code quality and correctness.

### Key Components

**Functions (3):**
- `fixture_changelog`: Fixture for the text of CHANGELOG.md.

    Returns
    -------
    str
- `fixture_pyproject_version`: Fixture for the version text of project.toml.

    Returns
    -------
    str
- `test_release_changelog`: Test that CHANGELOG.md and pyproject.toml contain correct version
    information.

    This test ve

**Dependencies:** 7 import statements


---
## Detailed Walkthrough
### Imports

The file imports the following dependencies:

```python
import operator
import re
from datetime import date
import databento
import pytest
import tomli
from tests import PROJECT_ROOT
```

### Functions

#### 1. `fixture_changelog`

**Signature:**
```python
def fixture_changelog() -> str
```

**Description:**
Fixture for the text of CHANGELOG.md.

    Returns
    -------
    str

#### 2. `fixture_pyproject_version`

**Signature:**
```python
def fixture_pyproject_version() -> str
```

**Description:**
Fixture for the version text of project.toml.

    Returns
    -------
    str

#### 3. `test_release_changelog`

**Signature:**
```python
def test_release_changelog(changelog: str, pyproject_version: str) -> None
```

**Description:**
Test that CHANGELOG.md and pyproject.toml contain correct version
    information.

    This test verifies that:
        - The version in `version.py` matches the latest release note
        - The version in `version.py` matches the version in `pyproject.toml`
        - The versions are unique.
        - The versions are ascending.
        - The release dates are chronological.

### Constants

- `CHANGELOG_RELEASE_TITLE`


---
## Usage Examples
No usage examples found. Refer to the source code and related test files.


---
## Performance & Security Notes
No significant security or performance concerns detected.

### Best Practices

- ✓ File uses docstrings for documentation
- ✓ File uses type hints for better code clarity


---
## Related Files
### Directly Related Files

- [databento/**/release.py](../../databento/**/release.py)

### Folder Context

This file is part of the `tests` directory. See the folder documentation at [folder index](../index.md).


---
## Testing
### Test File Information

This is a test file. It contains **1 test functions**:

- `test_release_changelog`: Test that CHANGELOG.md and pyproject.toml contain correct version
    informatio

### Running Tests

```bash
# Run this specific test file
pytest tests/test_release.py

# Run with verbose output
pytest tests/test_release.py -v

# Run with coverage
pytest tests/test_release.py --cov
```


---
