# Documentation: tests/test_historical_data.py
**File Path:** `tests/test_historical_data.py`
**File Size:** 3856 bytes
**Lines of Code:** 161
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
- **Filename:** `test_historical_data.py`
- **Extension:** `.py`
- **Directory:** `tests`
- **Relative Path:** `tests/test_historical_data.py`
- **Total Lines:** 161
- **Code Lines:** 103
- **Number of Classes:** 0
- **Number of Functions:** 7
- **Has Type Hints:** Yes
- **Has Docstrings:** Yes
- **Has Async Code:** No
- **Is Test File:** Yes

---
## Original Source Code
```py
import databento
import pytest
from databento.common.constants import SCHEMA_STRUCT_MAP


def test_mbo_fields() -> None:
    """
    Test that columns match the MBO struct.
    """
    # Arrange
    struct = SCHEMA_STRUCT_MAP[databento.Schema.MBO]

    fields = set(f for f in dir(struct) if not f.startswith(("_", "pretty_")))
    fields.remove("hd")
    fields.remove("record_size")
    fields.remove("size_hint")

    # Act
    difference = fields.symmetric_difference(struct._ordered_fields)

    # Assert
    assert not difference


@pytest.mark.parametrize(
    "schema,level_count",
    [
        (databento.Schema.TBBO, 1),
        (databento.Schema.MBP_1, 1),
        (databento.Schema.MBP_10, 10),
    ],
)
def test_mbp_fields(
    schema: databento.Schema,
    level_count: int,
) -> None:
    """
    Test that columns match the MBP structs.
    """
    # Arrange
    struct = SCHEMA_STRUCT_MAP[schema]

    fields = set(f for f in dir(struct) if not f.startswith(("_", "pretty_")))
    fields.remove("hd")
    fields.remove("record_size")
    fields.remove("size_hint")

    # Act
    difference = fields.symmetric_difference(struct._ordered_fields)

    # Assert
    assert "levels" in difference

    # bid/ask size, price, ct for each level, plus the levels field
    assert len(difference) == 6 * level_count + 1


@pytest.mark.parametrize(
    "schema",
    [
        databento.Schema.OHLCV_1S,
        databento.Schema.OHLCV_1M,
        databento.Schema.OHLCV_1H,
        databento.Schema.OHLCV_1D,
    ],
)
def test_ohlcv_fields(
    schema: databento.Schema,
) -> None:
    """
    Test that columns match the OHLCV structs.
    """
    # Arrange
    struct = SCHEMA_STRUCT_MAP[schema]

    fields = set(f for f in dir(struct) if not f.startswith(("_", "pretty_")))
    fields.remove("hd")
    fields.remove("record_size")
    fields.remove("size_hint")

    # Act
    difference = fields.symmetric_difference(struct._ordered_fields)

    # Assert
    assert not difference


def test_trades_struct() -> None:
    """
    Test that columns match the Trades struct.
    """
    # Arrange
    struct = SCHEMA_STRUCT_MAP[databento.Schema.TRADES]

    fields = set(f for f in dir(struct) if not f.startswith(("_", "pretty_")))
    fields.remove("hd")
    fields.remove("record_size")
    fields.remove("size_hint")

    # Act
    difference = fields.symmetric_difference(struct._ordered_fields)

    # Assert
    assert not difference


def test_definition_struct() -> None:
    """
    Test that columns match the Definition struct.
    """
    # Arrange
    struct = SCHEMA_STRUCT_MAP[databento.Schema.DEFINITION]

    fields = set(f for f in dir(struct) if not f.startswith(("_", "pretty_")))
    fields.remove("hd")
    fields.remove("record_size")
    fields.remove("size_hint")

    # Act
    difference = fields.symmetric_difference(struct._ordered_fields)

    # Assert
    assert not difference


def test_imbalance_struct() -> None:
    """
    Test that columns match the Imbalance struct.
    """
    # Arrange
    struct = SCHEMA_STRUCT_MAP[databento.Schema.IMBALANCE]

    fields = set(f for f in dir(struct) if not f.startswith(("_", "pretty_")))
    fields.remove("hd")
    fields.remove("record_size")
    fields.remove("size_hint")

    # Act
    difference = fields.symmetric_difference(struct._ordered_fields)

    # Assert
    assert not difference


def test_statistics_struct() -> None:
    """
    Test that columns match the Statistics struct.
    """
    # Arrange
    struct = SCHEMA_STRUCT_MAP[databento.Schema.STATISTICS]

    fields = set(f for f in dir(struct) if not f.startswith(("_", "pretty_")))
    fields.remove("hd")
    fields.remove("record_size")
    fields.remove("size_hint")

    # Act
    difference = fields.symmetric_difference(struct._ordered_fields)

    # Assert
    assert not difference

```

---
## High-Level Overview
### Purpose

This is a **test file** for the databento-python project. It contains unit tests and test fixtures to ensure code quality and correctness.

### Key Components

**Functions (7):**
- `test_mbo_fields`: Test that columns match the MBO struct.
- `test_mbp_fields`: Test that columns match the MBP structs.
- `test_ohlcv_fields`: Test that columns match the OHLCV structs.
- `test_trades_struct`: Test that columns match the Trades struct.
- `test_definition_struct`: Test that columns match the Definition struct.
- `test_imbalance_struct`: Test that columns match the Imbalance struct.
- `test_statistics_struct`: Test that columns match the Statistics struct.

**Dependencies:** 3 import statements


---
## Detailed Walkthrough
### Imports

The file imports the following dependencies:

```python
import databento
import pytest
from databento.common.constants import SCHEMA_STRUCT_MAP
```

### Functions

#### 1. `test_mbo_fields`

**Signature:**
```python
def test_mbo_fields() -> None
```

**Description:**
Test that columns match the MBO struct.

#### 2. `test_mbp_fields`

**Signature:**
```python
def test_mbp_fields(
    schema: databento.Schema,
    level_count: int,
) -> None
```

**Description:**
Test that columns match the MBP structs.

#### 3. `test_ohlcv_fields`

**Signature:**
```python
def test_ohlcv_fields(
    schema: databento.Schema,
) -> None
```

**Description:**
Test that columns match the OHLCV structs.

#### 4. `test_trades_struct`

**Signature:**
```python
def test_trades_struct() -> None
```

**Description:**
Test that columns match the Trades struct.

#### 5. `test_definition_struct`

**Signature:**
```python
def test_definition_struct() -> None
```

**Description:**
Test that columns match the Definition struct.

#### 6. `test_imbalance_struct`

**Signature:**
```python
def test_imbalance_struct() -> None
```

**Description:**
Test that columns match the Imbalance struct.

#### 7. `test_statistics_struct`

**Signature:**
```python
def test_statistics_struct() -> None
```

**Description:**
Test that columns match the Statistics struct.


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

- [databento/**/historical_data.py](../../databento/**/historical_data.py)
- [databento/common/constants.py](../../databento/common/constants.py)

### Folder Context

This file is part of the `tests` directory. See the folder documentation at [folder index](../index.md).


---
## Testing
### Test File Information

This is a test file. It contains **7 test functions**:

- `test_mbo_fields`: Test that columns match the MBO struct.
- `test_mbp_fields`: Test that columns match the MBP structs.
- `test_ohlcv_fields`: Test that columns match the OHLCV structs.
- `test_trades_struct`: Test that columns match the Trades struct.
- `test_definition_struct`: Test that columns match the Definition struct.
- `test_imbalance_struct`: Test that columns match the Imbalance struct.
- `test_statistics_struct`: Test that columns match the Statistics struct.

### Running Tests

```bash
# Run this specific test file
pytest tests/test_historical_data.py

# Run with verbose output
pytest tests/test_historical_data.py -v

# Run with coverage
pytest tests/test_historical_data.py --cov
```


---
