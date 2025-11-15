# Documentation: tests/test_common_cram.py
**File Path:** `tests/test_common_cram.py`
**File Size:** 1037 bytes
**Lines of Code:** 42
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
- **Filename:** `test_common_cram.py`
- **Extension:** `.py`
- **Directory:** `tests`
- **Relative Path:** `tests/test_common_cram.py`
- **Total Lines:** 42
- **Code Lines:** 34
- **Number of Classes:** 0
- **Number of Functions:** 1
- **Has Type Hints:** Yes
- **Has Docstrings:** Yes
- **Has Async Code:** No
- **Is Test File:** Yes

---
## Original Source Code
```py
"""
Unit tests for CRAM.
"""

import pytest
from databento.common import cram


@pytest.mark.parametrize(
    "challenge,key,expected",
    [
        pytest.param(
            "abcd1234",
            "db-unittestapikey1234567890FFFFF",
            "be87ce3d564b64481d4ad1902e2b41b26e3eef62b9de37d87eb4a1d4a5199b6f-FFFFF",
        ),
    ],
)
def test_get_challenge_response(
    challenge: str,
    key: str,
    expected: str,
) -> None:
    """
    A challenge response is of the form {hash}-{bucket_id}.

        - hash is a sha256 of the user's API key and CRAM challenge.
        - bucket_id is the last 5 characters of the user's API key.
    The hash calculated using the sha256 algorithm.
    The digest is the following string {key}|{challenge} where:
        - key is the user's API key
        - challenge is the CRAM challenge, this is salt for the hash.

    """
    # Arrange, Act
    response = cram.get_challenge_response(
        challenge=challenge,
        key=key,
    )

    # Assert
    assert response == expected

```

---
## High-Level Overview
### Purpose

This is a **test file** for the databento-python project. It contains unit tests and test fixtures to ensure code quality and correctness.

### Key Components

**Functions (1):**
- `test_get_challenge_response`: A challenge response is of the form {hash}-{bucket_id}.

        - hash is a sha256 of the user's AP

**Dependencies:** 2 import statements


---
## Detailed Walkthrough
### Imports

The file imports the following dependencies:

```python
import pytest
from databento.common import cram
```

### Functions

#### 1. `test_get_challenge_response`

**Signature:**
```python
def test_get_challenge_response(
    challenge: str,
    key: str,
    expected: str,
) -> None
```

**Description:**
A challenge response is of the form {hash}-{bucket_id}.

        - hash is a sha256 of the user's API key and CRAM challenge.
        - bucket_id is the last 5 characters of the user's API key.
    The hash calculated using the sha256 algorithm.
    The digest is the following string {key}|{challenge} where:
        - key is the user's API key
        - challenge is the CRAM challenge, this is salt for the hash.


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

- [databento/**/common_cram.py](../../databento/**/common_cram.py)
- [databento/common.py](../../databento/common.py)

### Folder Context

This file is part of the `tests` directory. See the folder documentation at [folder index](../index.md).


---
## Testing
### Test File Information

This is a test file. It contains **1 test functions**:

- `test_get_challenge_response`: A challenge response is of the form {hash}-{bucket_id}.

        - hash is a sha

### Running Tests

```bash
# Run this specific test file
pytest tests/test_common_cram.py

# Run with verbose output
pytest tests/test_common_cram.py -v

# Run with coverage
pytest tests/test_common_cram.py --cov
```


---
