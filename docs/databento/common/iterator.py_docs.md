# Documentation: databento/common/iterator.py
**File Path:** `databento/common/iterator.py`
**File Size:** 680 bytes
**Lines of Code:** 34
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
- **Filename:** `iterator.py`
- **Extension:** `.py`
- **Directory:** `databento/common`
- **Relative Path:** `databento/common/iterator.py`
- **Total Lines:** 34
- **Code Lines:** 25
- **Number of Classes:** 0
- **Number of Functions:** 1
- **Has Type Hints:** Yes
- **Has Docstrings:** Yes
- **Has Async Code:** No
- **Is Test File:** No

---
## Original Source Code
```py
import itertools
from collections.abc import Iterable
from typing import TypeVar


_C = TypeVar("_C")


def chunk(iterable: Iterable[_C], size: int) -> Iterable[tuple[_C, ...]]:
    """
    Break an iterable into chunks with a length of at most `size`.

    Parameters
    ----------
    iterable: Iterable[_C]
        The iterable to break up.
    size : int
        The maximum size of each chunk.

    Returns
    -------
    Iterable[_C]

    Raises
    ------
    ValueError
        If `size` is less than 1.

    """
    if size < 1:
        raise ValueError("size must be at least 1")

    it = iter(iterable)
    return iter(lambda: tuple(itertools.islice(it, size)), ())

```

---
## High-Level Overview
### Purpose

This Python module provides core functionality for the databento-python library. ### Key Components

**Functions (1):**
- `chunk`: Break an iterable into chunks with a length of at most `size`.

    Parameters
    ----------
    it

**Dependencies:** 3 import statements


---
## Detailed Walkthrough
### Imports

The file imports the following dependencies:

```python
import itertools
from collections.abc import Iterable
from typing import TypeVar
```

### Functions

#### 1. `chunk`

**Signature:**
```python
def chunk(iterable: Iterable[_C], size: int) -> Iterable[tuple[_C, ...]]
```

**Description:**
Break an iterable into chunks with a length of at most `size`.

    Parameters
    ----------
    iterable: Iterable[_C]
        The iterable to break up.
    size : int
        The maximum size of each chunk.

    Returns
    -------
    Iterable[_C]

    Raises
    ------
    ValueError
        If `size` is less than 1.

### Constants

- `_C`


---
## Usage Examples
No usage examples found. Refer to the source code and related test files.


---
## Performance & Security Notes
No significant security or performance concerns detected.

### Best Practices

- ✓ File uses docstrings for documentation
- ✓ File uses type hints for better code clarity
- ✓ File imports typing module for advanced type annotations


---
## Related Files
### Directly Related Files

- [tests/**/test_iterator.py](../../tests/**/test_iterator.py)

### Folder Context

This file is part of the `databento/common` directory. See the folder documentation at [folder index](../index.md).


---
## Testing
### Testing This Module

Tests for this module may be located in:
- `tests/test_iterator.py`
- `tests/**/test_*iterator*.py`

Run all tests:
```bash
pytest
```


---
