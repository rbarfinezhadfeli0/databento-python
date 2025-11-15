# Documentation: tests/test_live_session.py
**File Path:** `tests/test_live_session.py`
**File Size:** 982 bytes
**Lines of Code:** 46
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
- **Filename:** `test_live_session.py`
- **Extension:** `.py`
- **Directory:** `tests`
- **Relative Path:** `tests/test_live_session.py`
- **Total Lines:** 46
- **Code Lines:** 30
- **Number of Classes:** 0
- **Number of Functions:** 2
- **Has Type Hints:** Yes
- **Has Docstrings:** Yes
- **Has Async Code:** No
- **Is Test File:** Yes

---
## Original Source Code
```py
import pytest
from databento.common.error import BentoError
from databento.live.session import DBNQueue


def test_dbn_queue_put(
    timeout: float = 0.01,
) -> None:
    """
    Test that DBNQueue.put raises a BentoError if disabled.

    The `timeout` is required, otherwise we will block forever.

    """
    # Arrange
    queue = DBNQueue()

    # Act, Assert
    with pytest.raises(BentoError):
        queue.put(None, timeout=timeout)

    queue.enable()
    queue.put(None, timeout=timeout)

    queue.disable()
    with pytest.raises(BentoError):
        queue.put(None, timeout=timeout)


def test_dbn_queue_put_nowait() -> None:
    """
    Test that DBNQueue.put_nowait raises a BentoError if disabled.
    """
    # Arrange
    queue = DBNQueue()

    # Act, Assert
    with pytest.raises(BentoError):
        queue.put_nowait(None)

    queue.enable()
    queue.put_nowait(None)

    queue.disable()
    with pytest.raises(BentoError):
        queue.put_nowait(None)

```

---
## High-Level Overview
### Purpose

This is a **test file** for the databento-python project. It contains unit tests and test fixtures to ensure code quality and correctness.

### Key Components

**Functions (2):**
- `test_dbn_queue_put`: Test that DBNQueue.put raises a BentoError if disabled.

    The `timeout` is required, otherwise we
- `test_dbn_queue_put_nowait`: Test that DBNQueue.put_nowait raises a BentoError if disabled.

**Dependencies:** 3 import statements


---
## Detailed Walkthrough
### Imports

The file imports the following dependencies:

```python
import pytest
from databento.common.error import BentoError
from databento.live.session import DBNQueue
```

### Functions

#### 1. `test_dbn_queue_put`

**Signature:**
```python
def test_dbn_queue_put(
    timeout: float = 0.01,
) -> None
```

**Description:**
Test that DBNQueue.put raises a BentoError if disabled.

    The `timeout` is required, otherwise we will block forever.

#### 2. `test_dbn_queue_put_nowait`

**Signature:**
```python
def test_dbn_queue_put_nowait() -> None
```

**Description:**
Test that DBNQueue.put_nowait raises a BentoError if disabled.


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

- [databento/**/live_session.py](../../databento/**/live_session.py)
- [databento/common/error.py](../../databento/common/error.py)
- [databento/live/session.py](../../databento/live/session.py)

### Folder Context

This file is part of the `tests` directory. See the folder documentation at [folder index](../index.md).


---
## Testing
### Test File Information

This is a test file. It contains **2 test functions**:

- `test_dbn_queue_put`: Test that DBNQueue.put raises a BentoError if disabled.

    The `timeout` is re
- `test_dbn_queue_put_nowait`: Test that DBNQueue.put_nowait raises a BentoError if disabled.

### Running Tests

```bash
# Run this specific test file
pytest tests/test_live_session.py

# Run with verbose output
pytest tests/test_live_session.py -v

# Run with coverage
pytest tests/test_live_session.py --cov
```


---
