# Documentation: tests/test_bento_data_source.py
**File Path:** `tests/test_bento_data_source.py`
**File Size:** 1649 bytes
**Lines of Code:** 66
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
- **Filename:** `test_bento_data_source.py`
- **Extension:** `.py`
- **Directory:** `tests`
- **Relative Path:** `tests/test_bento_data_source.py`
- **Total Lines:** 66
- **Code Lines:** 55
- **Number of Classes:** 0
- **Number of Functions:** 2
- **Has Type Hints:** Yes
- **Has Docstrings:** Yes
- **Has Async Code:** No
- **Is Test File:** Yes

---
## Original Source Code
```py
import pathlib
from typing import Callable

import pytest
from databento.common.dbnstore import FileDataSource
from databento.common.dbnstore import MemoryDataSource
from databento.common.publishers import Dataset
from databento_dbn import Schema


@pytest.mark.parametrize(
    "dataset",
    [
        Dataset.GLBX_MDP3,
        Dataset.XNAS_ITCH,
        Dataset.OPRA_PILLAR,
        Dataset.DBEQ_BASIC,
        Dataset.IFEU_IMPACT,
        Dataset.NDEX_IMPACT,
    ],
)
@pytest.mark.parametrize("schema", [pytest.param(x) for x in Schema.variants()])
def test_memory_data_source(
    test_data: Callable[[Dataset, Schema], bytes],
    dataset: Dataset,
    schema: Schema,
) -> None:
    """
    Test create of MemoryDataSource.
    """
    # Arrange, Act
    data = test_data(dataset, schema)
    data_source = MemoryDataSource(data)

    # Assert
    assert len(data) == data_source.nbytes
    assert repr(data) == data_source.name


@pytest.mark.parametrize(
    "dataset",
    [
        Dataset.GLBX_MDP3,
        Dataset.XNAS_ITCH,
        Dataset.OPRA_PILLAR,
        Dataset.DBEQ_BASIC,
        Dataset.IFEU_IMPACT,
        Dataset.NDEX_IMPACT,
    ],
)
@pytest.mark.parametrize("schema", [pytest.param(x) for x in Schema.variants()])
def test_file_data_source(
    test_data_path: Callable[[Dataset, Schema], pathlib.Path],
    dataset: Dataset,
    schema: Schema,
) -> None:
    """
    Test create of FileDataSource.
    """
    # Arrange, Act
    path = test_data_path(dataset, schema)
    data_source = FileDataSource(path)

    # Assert
    assert path.stat().st_size == data_source.nbytes
    assert path.name == data_source.name

```

---
## High-Level Overview
### Purpose

This is a **test file** for the databento-python project. It contains unit tests and test fixtures to ensure code quality and correctness.

### Key Components

**Functions (2):**
- `test_memory_data_source`: Test create of MemoryDataSource.
- `test_file_data_source`: Test create of FileDataSource.

**Dependencies:** 7 import statements


---
## Detailed Walkthrough
### Imports

The file imports the following dependencies:

```python
import pathlib
from typing import Callable
import pytest
from databento.common.dbnstore import FileDataSource
from databento.common.dbnstore import MemoryDataSource
from databento.common.publishers import Dataset
from databento_dbn import Schema
```

### Functions

#### 1. `test_memory_data_source`

**Signature:**
```python
def test_memory_data_source(
    test_data: Callable[[Dataset, Schema], bytes],
    dataset: Dataset,
    schema: Schema,
) -> None
```

**Description:**
Test create of MemoryDataSource.

#### 2. `test_file_data_source`

**Signature:**
```python
def test_file_data_source(
    test_data_path: Callable[[Dataset, Schema], pathlib.Path],
    dataset: Dataset,
    schema: Schema,
) -> None
```

**Description:**
Test create of FileDataSource.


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

- [databento/**/bento_data_source.py](../../databento/**/bento_data_source.py)
- [databento/common/dbnstore.py](../../databento/common/dbnstore.py)
- [databento/common/publishers.py](../../databento/common/publishers.py)

### Folder Context

This file is part of the `tests` directory. See the folder documentation at [folder index](../index.md).


---
## Testing
### Test File Information

This is a test file. It contains **2 test functions**:

- `test_memory_data_source`: Test create of MemoryDataSource.
- `test_file_data_source`: Test create of FileDataSource.

### Running Tests

```bash
# Run this specific test file
pytest tests/test_bento_data_source.py

# Run with verbose output
pytest tests/test_bento_data_source.py -v

# Run with coverage
pytest tests/test_bento_data_source.py --cov
```


---
