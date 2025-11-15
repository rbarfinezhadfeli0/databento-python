# Documentation: tests/test_historical_warnings.py
**File Path:** `tests/test_historical_warnings.py`
**File Size:** 2158 bytes
**Lines of Code:** 83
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
- **Filename:** `test_historical_warnings.py`
- **Extension:** `.py`
- **Directory:** `tests`
- **Relative Path:** `tests/test_historical_warnings.py`
- **Total Lines:** 83
- **Code Lines:** 68
- **Number of Classes:** 0
- **Number of Functions:** 2
- **Has Type Hints:** Yes
- **Has Docstrings:** Yes
- **Has Async Code:** No
- **Is Test File:** Yes

---
## Original Source Code
```py
import json

import pytest
from databento.common.http import check_backend_warnings
from requests import Response


@pytest.mark.parametrize(
    "header_field",
    [
        "X-Warning",
        "x-warning",
    ],
)
@pytest.mark.parametrize(
    "category, message, expected_category",
    [
        pytest.param("Warning", "this is a test", "BentoWarning"),
        pytest.param(
            "DeprecationWarning",
            "you're too old!",
            "BentoDeprecationWarning",
        ),
        pytest.param("Warning", "edge: case", "BentoWarning"),
        pytest.param("UnknownWarning", "", "BentoWarning"),
    ],
)
def test_backend_warning(
    header_field: str,
    category: str,
    message: str,
    expected_category: str,
) -> None:
    """
    Test that a backend warning in a response header is correctly parsed as a
    type of BentoWarning.
    """
    # Arrange
    response = Response()
    expected = f'["{category}: {message}"]'
    response.headers[header_field] = expected

    # Act
    with pytest.warns() as warnings:
        check_backend_warnings(response)

    # Assert
    assert len(warnings) == 1
    assert warnings.list[0].category.__name__ == expected_category
    assert str(warnings.list[0].message) == message


@pytest.mark.parametrize(
    "header_field",
    [
        "X-Warning",
        "x-warning",
    ],
)
def test_multiple_backend_warning(
    header_field: str,
) -> None:
    """
    Test that multiple backend warnings in a response header are supported.
    """
    # Arrange
    response = Response()
    backend_warnings = [
        "Warning: this is a test",
        "DeprecationWarning: you're too old!",
    ]
    response.headers[header_field] = json.dumps(backend_warnings)

    # Act
    with pytest.warns() as warnings:
        check_backend_warnings(response)

    # Assert
    assert len(warnings) == len(backend_warnings)
    assert warnings.list[0].category.__name__ == "BentoWarning"
    assert str(warnings.list[0].message) == "this is a test"
    assert warnings.list[1].category.__name__ == "BentoDeprecationWarning"
    assert str(warnings.list[1].message) == "you're too old!"

```

---
## High-Level Overview
### Purpose

This is a **test file** for the databento-python project. It contains unit tests and test fixtures to ensure code quality and correctness.

### Key Components

**Functions (2):**
- `test_backend_warning`: Test that a backend warning in a response header is correctly parsed as a
    type of BentoWarning.
- `test_multiple_backend_warning`: Test that multiple backend warnings in a response header are supported.

**Dependencies:** 4 import statements


---
## Detailed Walkthrough
### Imports

The file imports the following dependencies:

```python
import json
import pytest
from databento.common.http import check_backend_warnings
from requests import Response
```

### Functions

#### 1. `test_backend_warning`

**Signature:**
```python
def test_backend_warning(
    header_field: str,
    category: str,
    message: str,
    expected_category: str,
) -> None
```

**Description:**
Test that a backend warning in a response header is correctly parsed as a
    type of BentoWarning.

#### 2. `test_multiple_backend_warning`

**Signature:**
```python
def test_multiple_backend_warning(
    header_field: str,
) -> None
```

**Description:**
Test that multiple backend warnings in a response header are supported.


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

- [databento/**/historical_warnings.py](../../databento/**/historical_warnings.py)
- [databento/common/http.py](../../databento/common/http.py)

### Folder Context

This file is part of the `tests` directory. See the folder documentation at [folder index](../index.md).


---
## Testing
### Test File Information

This is a test file. It contains **2 test functions**:

- `test_backend_warning`: Test that a backend warning in a response header is correctly parsed as a
    ty
- `test_multiple_backend_warning`: Test that multiple backend warnings in a response header are supported.

### Running Tests

```bash
# Run this specific test file
pytest tests/test_historical_warnings.py

# Run with verbose output
pytest tests/test_historical_warnings.py -v

# Run with coverage
pytest tests/test_historical_warnings.py --cov
```


---
