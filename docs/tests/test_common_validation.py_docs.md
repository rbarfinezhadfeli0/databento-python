# Documentation: tests/test_common_validation.py
**File Path:** `tests/test_common_validation.py`
**File Size:** 4978 bytes
**Lines of Code:** 182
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
- **Filename:** `test_common_validation.py`
- **Extension:** `.py`
- **Directory:** `tests`
- **Relative Path:** `tests/test_common_validation.py`
- **Total Lines:** 182
- **Code Lines:** 147
- **Number of Classes:** 0
- **Number of Functions:** 11
- **Has Type Hints:** Yes
- **Has Docstrings:** Yes
- **Has Async Code:** No
- **Is Test File:** Yes

---
## Original Source Code
```py
from __future__ import annotations

from enum import Enum
from pathlib import Path
from typing import Any

import pytest
from databento.common.validation import validate_enum
from databento.common.validation import validate_file_write_path
from databento.common.validation import validate_gateway
from databento.common.validation import validate_maybe_enum
from databento.common.validation import validate_path
from databento.common.validation import validate_semantic_string
from databento.common.validation import validate_smart_symbol
from databento_dbn import Encoding


@pytest.mark.parametrize(
    "value",
    [
        [None, 0],
    ],
)
def test_validate_path_given_wrong_types_raises_type_error(
    value: Any,
) -> None:
    # Arrange, Act, Assert
    with pytest.raises(TypeError):
        validate_path(value, "param")


def test_validate_file_write_path(
    tmp_path: Path,
) -> None:
    # Arrange, Act, Assert
    test_file = tmp_path / "test.file"
    validate_file_write_path(test_file, "param")


def test_validate_file_write_path_is_dir(
    tmp_path: Path,
) -> None:
    # Arrange, Act, Assert
    with pytest.raises(IsADirectoryError):
        validate_file_write_path(tmp_path, "param")


def test_validate_file_write_path_exists(
    tmp_path: Path,
) -> None:
    # Arrange, Act, Assert
    test_file = tmp_path / "test.file"
    test_file.touch()
    with pytest.raises(FileExistsError):
        validate_file_write_path(test_file, "param")


@pytest.mark.parametrize(
    "value, enum",
    [
        [None, Encoding],
    ],
)
def test_validate_enum_given_wrong_types_raises_type_error(
    value: Any,
    enum: type[Enum],
) -> None:
    # Arrange, Act, Assert
    with pytest.raises(ValueError):
        validate_enum(value, enum, "param")


def test_validate_enum_given_invalid_value_raises_value_error() -> None:
    # Arrange, Act, Assert
    with pytest.raises(ValueError):
        validate_enum("invalid", Encoding, "encoding")


@pytest.mark.parametrize(
    "value, enum, expected",
    [
        ["dbn", Encoding, "dbn"],
        ["DBN", Encoding, "dbn"],
        [Encoding.DBN, Encoding, "dbn"],
    ],
)
def test_validate_enum_given_valid_value_returns_expected_output(
    value: str | Enum,
    enum: type[Enum],
    expected: str | Enum,
) -> None:
    # Arrange, Act, Assert
    assert validate_enum(value, enum, "param") == expected


def test_validate_maybe_enum_give_none_returns_none() -> None:
    # Arrange, Act, Assert
    assert validate_maybe_enum(None, Encoding, "encoding") is None


@pytest.mark.parametrize(
    "url, expected",
    [
        pytest.param("databento.com", "https://databento.com"),
        pytest.param("hist.databento.com", "https://hist.databento.com"),
        pytest.param("http://databento.com", "https://databento.com"),
        pytest.param("http://hist.databento.com", "https://hist.databento.com"),
        pytest.param("//", ValueError),
        pytest.param("", ValueError),
    ],
)
def test_validate_gateway(
    url: str,
    expected: str | type[Exception],
) -> None:
    """
    Tests several correct and malformed URLs.
    """
    # Arrange, Act, Assert
    if isinstance(expected, str):
        assert validate_gateway(url) == expected
    else:
        with pytest.raises(expected):
            validate_gateway(url)


@pytest.mark.parametrize(
    "symbol, expected",
    [
        pytest.param("ES", "ES"),
        pytest.param("es", "ES"),
        pytest.param("ES.FUT", "ES.FUT"),
        pytest.param("es.opt", "ES.OPT"),
        pytest.param("ES.C.0", "ES.c.0"),
        pytest.param("es.c.5", "ES.c.5"),
        pytest.param(".v.2", ValueError),
        pytest.param("es..9", ValueError),
        pytest.param("es.n.", ValueError),
        pytest.param("es.c.5.0", ValueError),
        pytest.param("", ValueError),
    ],
)
def test_validate_smart_symbol(
    symbol: str,
    expected: str | type[Exception],
) -> None:
    """
    Test several correct smart symbols and invalid syntax.
    """
    # Arrange, Act, Assert
    if isinstance(expected, str):
        assert validate_smart_symbol(symbol) == expected
    else:
        with pytest.raises(expected):
            validate_smart_symbol(symbol)


@pytest.mark.parametrize(
    "value,expected",
    [
        pytest.param("nick", "nick"),
        pytest.param("", ValueError, id="empty"),
        pytest.param(" ", ValueError, id="whitespace"),
        pytest.param("foo\x00", ValueError, id="unprintable"),
    ],
)
def test_validate_semantic_string(
    value: str,
    expected: str | type[Exception],
) -> None:
    """
    Test that validate_semantic_string rejects string which are:
        - empty
        - whitespace
        - contain unprintable characters
    """
    # Arrange, Act, Assert
    if isinstance(expected, str):
        assert validate_semantic_string(value, "unittest") == expected
    else:
        with pytest.raises(expected):
            assert validate_semantic_string(value, "")

```

---
## High-Level Overview
### Purpose

This is a **test file** for the databento-python project. It contains unit tests and test fixtures to ensure code quality and correctness.

### Key Components

**Functions (11):**
- `test_validate_path_given_wrong_types_raises_type_error`: Function definition
- `test_validate_file_write_path`: Function definition
- `test_validate_file_write_path_is_dir`: Function definition
- `test_validate_file_write_path_exists`: Function definition
- `test_validate_enum_given_wrong_types_raises_type_error`: Function definition
- `test_validate_enum_given_invalid_value_raises_value_error`: Function definition
- `test_validate_enum_given_valid_value_returns_expected_output`: Function definition
- `test_validate_maybe_enum_give_none_returns_none`: Function definition
- `test_validate_gateway`: Tests several correct and malformed URLs.
- `test_validate_smart_symbol`: Test several correct smart symbols and invalid syntax.
- ... and 1 more functions

**Dependencies:** 13 import statements


---
## Detailed Walkthrough
### Imports

The file imports the following dependencies:

```python
from __future__ import annotations
from enum import Enum
from pathlib import Path
from typing import Any
import pytest
from databento.common.validation import validate_enum
from databento.common.validation import validate_file_write_path
from databento.common.validation import validate_gateway
from databento.common.validation import validate_maybe_enum
from databento.common.validation import validate_path
from databento.common.validation import validate_semantic_string
from databento.common.validation import validate_smart_symbol
from databento_dbn import Encoding
```

### Functions

#### 1. `test_validate_path_given_wrong_types_raises_type_error`

**Signature:**
```python
def test_validate_path_given_wrong_types_raises_type_error(
    value: Any,
) -> None
```

**Description:** Function `test_validate_path_given_wrong_types_raises_type_error` (no docstring provided)

#### 2. `test_validate_file_write_path`

**Signature:**
```python
def test_validate_file_write_path(
    tmp_path: Path,
) -> None
```

**Description:** Function `test_validate_file_write_path` (no docstring provided)

#### 3. `test_validate_file_write_path_is_dir`

**Signature:**
```python
def test_validate_file_write_path_is_dir(
    tmp_path: Path,
) -> None
```

**Description:** Function `test_validate_file_write_path_is_dir` (no docstring provided)

#### 4. `test_validate_file_write_path_exists`

**Signature:**
```python
def test_validate_file_write_path_exists(
    tmp_path: Path,
) -> None
```

**Description:** Function `test_validate_file_write_path_exists` (no docstring provided)

#### 5. `test_validate_enum_given_wrong_types_raises_type_error`

**Signature:**
```python
def test_validate_enum_given_wrong_types_raises_type_error(
    value: Any,
    enum: type[Enum],
) -> None
```

**Description:** Function `test_validate_enum_given_wrong_types_raises_type_error` (no docstring provided)

#### 6. `test_validate_enum_given_invalid_value_raises_value_error`

**Signature:**
```python
def test_validate_enum_given_invalid_value_raises_value_error() -> None
```

**Description:** Function `test_validate_enum_given_invalid_value_raises_value_error` (no docstring provided)

#### 7. `test_validate_enum_given_valid_value_returns_expected_output`

**Signature:**
```python
def test_validate_enum_given_valid_value_returns_expected_output(
    value: str | Enum,
    enum: type[Enum],
    expected: str | Enum,
) -> None
```

**Description:** Function `test_validate_enum_given_valid_value_returns_expected_output` (no docstring provided)

#### 8. `test_validate_maybe_enum_give_none_returns_none`

**Signature:**
```python
def test_validate_maybe_enum_give_none_returns_none() -> None
```

**Description:** Function `test_validate_maybe_enum_give_none_returns_none` (no docstring provided)

#### 9. `test_validate_gateway`

**Signature:**
```python
def test_validate_gateway(
    url: str,
    expected: str | type[Exception],
) -> None
```

**Description:**
Tests several correct and malformed URLs.

#### 10. `test_validate_smart_symbol`

**Signature:**
```python
def test_validate_smart_symbol(
    symbol: str,
    expected: str | type[Exception],
) -> None
```

**Description:**
Test several correct smart symbols and invalid syntax.

#### 11. `test_validate_semantic_string`

**Signature:**
```python
def test_validate_semantic_string(
    value: str,
    expected: str | type[Exception],
) -> None
```

**Description:**
Test that validate_semantic_string rejects string which are:
        - empty
        - whitespace
        - contain unprintable characters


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

- [databento/**/common_validation.py](../../databento/**/common_validation.py)
- [databento/common/validation.py](../../databento/common/validation.py)

### Folder Context

This file is part of the `tests` directory. See the folder documentation at [folder index](../index.md).


---
## Testing
### Test File Information

This is a test file. It contains **11 test functions**:

- `test_validate_path_given_wrong_types_raises_type_error`: 
- `test_validate_file_write_path`: 
- `test_validate_file_write_path_is_dir`: 
- `test_validate_file_write_path_exists`: 
- `test_validate_enum_given_wrong_types_raises_type_error`: 
- `test_validate_enum_given_invalid_value_raises_value_error`: 
- `test_validate_enum_given_valid_value_returns_expected_output`: 
- `test_validate_maybe_enum_give_none_returns_none`: 
- `test_validate_gateway`: Tests several correct and malformed URLs.
- `test_validate_smart_symbol`: Test several correct smart symbols and invalid syntax.
- `test_validate_semantic_string`: Test that validate_semantic_string rejects string which are:
        - empty
   

### Running Tests

```bash
# Run this specific test file
pytest tests/test_common_validation.py

# Run with verbose output
pytest tests/test_common_validation.py -v

# Run with coverage
pytest tests/test_common_validation.py --cov
```


---
