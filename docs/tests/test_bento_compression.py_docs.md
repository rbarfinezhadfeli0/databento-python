# Documentation: tests/test_bento_compression.py
**File Path:** `tests/test_bento_compression.py`
**File Size:** 1543 bytes
**Lines of Code:** 63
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
- **Filename:** `test_bento_compression.py`
- **Extension:** `.py`
- **Directory:** `tests`
- **Relative Path:** `tests/test_bento_compression.py`
- **Total Lines:** 63
- **Code Lines:** 51
- **Number of Classes:** 0
- **Number of Functions:** 2
- **Has Type Hints:** Yes
- **Has Docstrings:** Yes
- **Has Async Code:** No
- **Is Test File:** Yes

---
## Original Source Code
```py
"""
Unit tests for DBNStore compression.
"""

from io import BytesIO

import pytest
from databento.common.dbnstore import is_dbn
from databento.common.dbnstore import is_zstandard


@pytest.mark.parametrize(
    "data,expected",
    [
        pytest.param(b"DBN", True),
        pytest.param(b"123", False, id="mismatch"),
        pytest.param(b"", False, id="empty"),
    ],
)
def test_is_dbn(data: bytes, expected: bool) -> None:
    """
    Test that buffers that start with DBN are identified as DBN files.
    """
    # Arrange, Act
    reader = BytesIO(data)

    # Assert
    assert is_dbn(reader) == expected


@pytest.mark.parametrize(
    "data,expected",
    [
        pytest.param(
            0x28_B5_2F_FD_04_58_6C_08_00_02_CE_33_38_30_8F_D3_18_88.to_bytes(18, "big"),
            True,
            id="standard_frame",
        ),
        pytest.param(
            0x50_2A_4D_18_94_00_00_00_44_42_5A_01_47_4C_42_58_2E_4D.to_bytes(18, "big"),
            True,
            id="skippable_frame",
        ),
        pytest.param(
            0x44_42_4E_01_C6_00_00_00_47_4C_42_58_2E_4D_44_50_33_00.to_bytes(
                18,
                "little",
            ),
            False,
            id="mismatch",
        ),
        pytest.param(b"", False, id="empty"),
    ],
)
def test_is_zstandard(data: bytes, expected: bool) -> None:
    """
    Test that buffers that contain ZSTD data are correctly identified.
    """
    # Arrange, Act
    reader = BytesIO(data)

    # Assert
    assert is_zstandard(reader) == expected

```

---
## High-Level Overview
### Purpose

This is a **test file** for the databento-python project. It contains unit tests and test fixtures to ensure code quality and correctness.

### Key Components

**Functions (2):**
- `test_is_dbn`: Test that buffers that start with DBN are identified as DBN files.
- `test_is_zstandard`: Test that buffers that contain ZSTD data are correctly identified.

**Dependencies:** 4 import statements


---
## Detailed Walkthrough
### Imports

The file imports the following dependencies:

```python
from io import BytesIO
import pytest
from databento.common.dbnstore import is_dbn
from databento.common.dbnstore import is_zstandard
```

### Functions

#### 1. `test_is_dbn`

**Signature:**
```python
def test_is_dbn(data: bytes, expected: bool) -> None
```

**Description:**
Test that buffers that start with DBN are identified as DBN files.

#### 2. `test_is_zstandard`

**Signature:**
```python
def test_is_zstandard(data: bytes, expected: bool) -> None
```

**Description:**
Test that buffers that contain ZSTD data are correctly identified.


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

- [databento/**/bento_compression.py](../../databento/**/bento_compression.py)
- [databento/common/dbnstore.py](../../databento/common/dbnstore.py)

### Folder Context

This file is part of the `tests` directory. See the folder documentation at [folder index](../index.md).


---
## Testing
### Test File Information

This is a test file. It contains **2 test functions**:

- `test_is_dbn`: Test that buffers that start with DBN are identified as DBN files.
- `test_is_zstandard`: Test that buffers that contain ZSTD data are correctly identified.

### Running Tests

```bash
# Run this specific test file
pytest tests/test_bento_compression.py

# Run with verbose output
pytest tests/test_bento_compression.py -v

# Run with coverage
pytest tests/test_bento_compression.py --cov
```


---
