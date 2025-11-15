# Documentation: tests/mockliveserver/source.py
**File Path:** `tests/mockliveserver/source.py`
**File Size:** 1191 bytes
**Lines of Code:** 43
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
- **Filename:** `source.py`
- **Extension:** `.py`
- **Directory:** `tests/mockliveserver`
- **Relative Path:** `tests/mockliveserver/source.py`
- **Total Lines:** 43
- **Code Lines:** 32
- **Number of Classes:** 2
- **Number of Functions:** 5
- **Has Type Hints:** Yes
- **Has Docstrings:** No
- **Has Async Code:** No
- **Is Test File:** No

---
## Original Source Code
```py
from collections.abc import Generator
from collections.abc import Iterator
from pathlib import Path
from typing import IO
from typing import Final
from typing import Protocol

import zstandard
from databento.common.dbnstore import is_zstandard
from databento_dbn import Compression


FILE_READ_SIZE: Final = 2**10


class ReplayProtocol(Protocol):
    @property
    def name(self) -> str: ...

    def __iter__(self) -> Iterator[bytes]: ...


class FileReplay(ReplayProtocol):
    def __init__(self, dbn_file: Path):
        self._dbn_file = dbn_file
        self._compression = Compression.NONE

        with self._dbn_file.open("rb") as dbn:
            if is_zstandard(dbn):
                self._compression = Compression.ZSTD

    @property
    def name(self) -> str:
        return self._dbn_file.name

    def __iter__(self) -> Generator[bytes, None, None]:
        with self._dbn_file.open("rb") as dbn:
            if self._compression == Compression.ZSTD:
                reader: IO[bytes] = zstandard.ZstdDecompressor().stream_reader(dbn)
            else:
                reader = dbn
            while next_bytes := reader.read(FILE_READ_SIZE):
                yield next_bytes

```

---
## High-Level Overview
### Purpose

This Python module provides core functionality for the databento-python library. ### Key Components

**Classes (2):**
- `ReplayProtocol`: Class definition
- `FileReplay`: Class definition

**Functions (5):**
- `name`: Function definition
- `__iter__`: Function definition
- `__init__`: Function definition
- `name`: Function definition
- `__iter__`: Function definition

**Dependencies:** 9 import statements


---
## Detailed Walkthrough
### Imports

The file imports the following dependencies:

```python
from collections.abc import Generator
from collections.abc import Iterator
from pathlib import Path
from typing import IO
from typing import Final
from typing import Protocol
import zstandard
from databento.common.dbnstore import is_zstandard
from databento_dbn import Compression
```

### Classes

#### 1. `ReplayProtocol`

**Description:** Class `ReplayProtocol` (no docstring provided)

#### 2. `FileReplay`

**Description:** Class `FileReplay` (no docstring provided)

### Functions

#### 1. `name`

**Signature:**
```python
def name(self) -> str
```

**Description:** Function `name` (no docstring provided)

#### 2. `__iter__`

**Signature:**
```python
def __iter__(self) -> Iterator[bytes]
```

**Description:** Function `__iter__` (no docstring provided)

#### 3. `__init__`

**Signature:**
```python
def __init__(self, dbn_file: Path)
```

**Description:** Function `__init__` (no docstring provided)

#### 4. `name`

**Signature:**
```python
def name(self) -> str
```

**Description:** Function `name` (no docstring provided)

#### 5. `__iter__`

**Signature:**
```python
def __iter__(self) -> Generator[bytes, None, None]
```

**Description:** Function `__iter__` (no docstring provided)


---
## Usage Examples
No usage examples found. Refer to the source code and related test files.


---
## Performance & Security Notes
No significant security or performance concerns detected.

### Best Practices

- ✓ File uses type hints for better code clarity
- ✓ File imports typing module for advanced type annotations


---
## Related Files
### Directly Related Files

- [databento/common/dbnstore.py](../../databento/common/dbnstore.py)

### Folder Context

This file is part of the `tests/mockliveserver` directory. See the folder documentation at [folder index](../index.md).


---
## Testing
### Testing This Module

Tests for this module may be located in:
- `tests/test_source.py`
- `tests/**/test_*source*.py`

Run all tests:
```bash
pytest
```


---
