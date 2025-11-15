# Documentation: tests/test_common_enums.py
**File Path:** `tests/test_common_enums.py`
**File Size:** 6215 bytes
**Lines of Code:** 232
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
- **Filename:** `test_common_enums.py`
- **Extension:** `.py`
- **Directory:** `tests`
- **Relative Path:** `tests/test_common_enums.py`
- **Total Lines:** 232
- **Code Lines:** 174
- **Number of Classes:** 0
- **Number of Functions:** 9
- **Has Type Hints:** Yes
- **Has Docstrings:** Yes
- **Has Async Code:** No
- **Is Test File:** Yes

---
## Original Source Code
```py
"""
Unit tests for databento.common.enums.
"""

from enum import Enum
from enum import Flag
from itertools import combinations
from typing import Final

import pytest
from databento.common.enums import Delivery
from databento.common.enums import FeedMode
from databento.common.enums import HistoricalGateway
from databento.common.enums import Packaging
from databento.common.enums import RecordFlags
from databento.common.enums import RollRule
from databento.common.enums import SplitDuration
from databento.common.enums import StringyMixin
from databento.common.enums import SymbologyResolution
from databento.common.publishers import Dataset
from databento_dbn import Compression
from databento_dbn import DBNError
from databento_dbn import Encoding
from databento_dbn import Schema
from databento_dbn import SType


NATIVE_ENUMS: Final = (
    Dataset,
    FeedMode,
    HistoricalGateway,
    Packaging,
    Delivery,
    RecordFlags,
    RollRule,
    SplitDuration,
    SymbologyResolution,
)

DBN_ENUMS: Final = (
    Compression,
    Encoding,
    Schema,
    SType,
)


@pytest.mark.parametrize(
    "enum_type",
    (pytest.param(enum) for enum in NATIVE_ENUMS if issubclass(enum, int)),
)
def test_int_enum_string_coercion(enum_type: type[Enum]) -> None:
    """
    Test the int coercion for integer enumerations.

    See: databento.common.enums.coercible

    """
    # Arrange, Act, Assert
    for variant in enum_type:
        assert variant == enum_type(str(variant.value))
        with pytest.raises(ValueError):
            enum_type("NaN")  # sanity


@pytest.mark.parametrize(
    "enum_type",
    (pytest.param(enum) for enum in NATIVE_ENUMS if issubclass(enum, str)),
)
def test_str_enum_case_coercion(enum_type: type[Enum]) -> None:
    """
    Test the lowercase name coercion for string enumerations.

    See: databento.common.enums.coercible

    """
    # Arrange, Act, Assert
    for enum in enum_type:
        assert enum == enum_type(enum.value.lower())
        assert enum == enum_type(enum.value.upper())
        with pytest.raises(ValueError):
            enum_type("foo")  # sanity


@pytest.mark.parametrize(
    "enum_type",
    NATIVE_ENUMS,
)
def test_enum_name_coercion(enum_type: type[Enum]) -> None:
    """
    Test that enums can be coerced from the member names.

    This includes case and dash conversion to underscores.
    See: databento.common.enums.coercible

    """
    # Arrange, Act
    if enum_type in (Compression, Encoding, Schema, SType):
        enum_it = iter(enum_type.variants())  # type: ignore [attr-defined]
    else:
        enum_it = iter(enum_type)

    # Assert
    for enum in enum_it:
        assert enum == enum_type(enum.name)
        assert enum == enum_type(enum.name.replace("_", "-"))
        assert enum == enum_type(enum.name.lower())
        assert enum == enum_type(enum.name.upper())
        with pytest.raises(ValueError):
            enum_type("bar")  # sanity


@pytest.mark.parametrize(
    "enum_type",
    DBN_ENUMS,
)
def test_dbn_enum_name_coercion(enum_type: type[Enum]) -> None:
    """
    Test that DBN enums can be coerced from the member names.

    This includes case and dash conversion to underscores.

    """
    # Arrange, Act
    if enum_type in (Compression, Encoding, Schema, SType):
        enum_it = iter(enum_type.variants())  # type: ignore [attr-defined]
    else:
        enum_it = iter(enum_type)

    # Assert
    for enum in enum_it:
        assert enum == enum_type(enum.name)
        assert enum == enum_type(enum.name.replace("_", "-"))
        assert enum == enum_type(enum.name.lower())
        assert enum == enum_type(enum.name.upper())
        with pytest.raises(DBNError):
            enum_type("bar")  # sanity


@pytest.mark.parametrize(
    "enum_type",
    (pytest.param(enum) for enum in NATIVE_ENUMS),
)
def test_enum_none_not_coercible(enum_type: type[Enum]) -> None:
    """
    Test that None type is not coercible and raises a TypeError.

    See: databento.common.enum.coercible

    """
    # Arrange, Act
    if enum_type == Compression:
        enum_type(None)
    else:
        # Assert
        with pytest.raises(ValueError):
            enum_type(None)


@pytest.mark.parametrize(
    "enum_type",
    (pytest.param(enum) for enum in DBN_ENUMS),
)
def test_dbn_enum_none_not_coercible(enum_type: type[Enum]) -> None:
    """
    Test that None type is not coercible and raises a TypeError.
    """
    # Arrange, Act
    if enum_type == Compression:
        enum_type(None)
    else:
        # Assert
        with pytest.raises(DBNError):
            enum_type(None)


@pytest.mark.parametrize(
    "enum_type",
    (pytest.param(enum) for enum in NATIVE_ENUMS if issubclass(enum, int)),
)
def test_int_enum_stringy_mixin(enum_type: type[Enum]) -> None:
    """
    Test the StringyMixin for integer enumerations.

    See: databento.common.enum.StringyMixin

    """
    # Arrange, Act
    if not issubclass(enum_type, StringyMixin):
        pytest.skip(f"{type(enum_type)} is not a subclass of StringyMixin")

    # Assert
    for enum in enum_type:
        assert str(enum) == enum.name.lower()


@pytest.mark.parametrize(
    "enum_type",
    (pytest.param(enum) for enum in NATIVE_ENUMS if issubclass(enum, str)),
)
def test_str_enum_stringy_mixin(enum_type: type[Enum]) -> None:
    """
    Test the StringyMixin for string enumerations.

    See: databento.common.enum.StringyMixin

    """
    # Arrange, Act
    if not issubclass(enum_type, StringyMixin):
        pytest.skip(f"{type(enum_type)} is not a subclass of StringyMixin")

    # Assert
    for enum in enum_type:
        assert str(enum) == enum.value


@pytest.mark.parametrize(
    "enum_type",
    (pytest.param(enum) for enum in NATIVE_ENUMS if issubclass(enum, Flag)),
)
def test_int_flags_stringy_mixin(enum_type: type[Flag]) -> None:
    """
    Test that combinations of int flags are displayed properly.
    """
    # Arrange, Act
    for value in map(sum, combinations(enum_type, 2)):  # type: ignore [arg-type]
        record_flags = enum_type(value)

        # Assert
        assert str(record_flags) == ", ".join(
            f.name.lower() for f in enum_type if f in record_flags
        )

```

---
## High-Level Overview
### Purpose

This is a **test file** for the databento-python project. It contains unit tests and test fixtures to ensure code quality and correctness.

### Key Components

**Functions (9):**
- `test_int_enum_string_coercion`: Test the int coercion for integer enumerations.

    See: databento.common.enums.coercible
- `test_str_enum_case_coercion`: Test the lowercase name coercion for string enumerations.

    See: databento.common.enums.coercible
- `test_enum_name_coercion`: Test that enums can be coerced from the member names.

    This includes case and dash conversion to
- `test_dbn_enum_name_coercion`: Test that DBN enums can be coerced from the member names.

    This includes case and dash conversio
- `test_enum_none_not_coercible`: Test that None type is not coercible and raises a TypeError.

    See: databento.common.enum.coercib
- `test_dbn_enum_none_not_coercible`: Test that None type is not coercible and raises a TypeError.
- `test_int_enum_stringy_mixin`: Test the StringyMixin for integer enumerations.

    See: databento.common.enum.StringyMixin
- `test_str_enum_stringy_mixin`: Test the StringyMixin for string enumerations.

    See: databento.common.enum.StringyMixin
- `test_int_flags_stringy_mixin`: Test that combinations of int flags are displayed properly.

**Dependencies:** 20 import statements


---
## Detailed Walkthrough
### Imports

The file imports the following dependencies:

```python
from enum import Enum
from enum import Flag
from itertools import combinations
from typing import Final
import pytest
from databento.common.enums import Delivery
from databento.common.enums import FeedMode
from databento.common.enums import HistoricalGateway
from databento.common.enums import Packaging
from databento.common.enums import RecordFlags
from databento.common.enums import RollRule
from databento.common.enums import SplitDuration
from databento.common.enums import StringyMixin
from databento.common.enums import SymbologyResolution
from databento.common.publishers import Dataset
from databento_dbn import Compression
from databento_dbn import DBNError
from databento_dbn import Encoding
from databento_dbn import Schema
from databento_dbn import SType
```

### Functions

#### 1. `test_int_enum_string_coercion`

**Signature:**
```python
def test_int_enum_string_coercion(enum_type: type[Enum]) -> None
```

**Description:**
Test the int coercion for integer enumerations.

    See: databento.common.enums.coercible

#### 2. `test_str_enum_case_coercion`

**Signature:**
```python
def test_str_enum_case_coercion(enum_type: type[Enum]) -> None
```

**Description:**
Test the lowercase name coercion for string enumerations.

    See: databento.common.enums.coercible

#### 3. `test_enum_name_coercion`

**Signature:**
```python
def test_enum_name_coercion(enum_type: type[Enum]) -> None
```

**Description:**
Test that enums can be coerced from the member names.

    This includes case and dash conversion to underscores.
    See: databento.common.enums.coercible

#### 4. `test_dbn_enum_name_coercion`

**Signature:**
```python
def test_dbn_enum_name_coercion(enum_type: type[Enum]) -> None
```

**Description:**
Test that DBN enums can be coerced from the member names.

    This includes case and dash conversion to underscores.

#### 5. `test_enum_none_not_coercible`

**Signature:**
```python
def test_enum_none_not_coercible(enum_type: type[Enum]) -> None
```

**Description:**
Test that None type is not coercible and raises a TypeError.

    See: databento.common.enum.coercible

#### 6. `test_dbn_enum_none_not_coercible`

**Signature:**
```python
def test_dbn_enum_none_not_coercible(enum_type: type[Enum]) -> None
```

**Description:**
Test that None type is not coercible and raises a TypeError.

#### 7. `test_int_enum_stringy_mixin`

**Signature:**
```python
def test_int_enum_stringy_mixin(enum_type: type[Enum]) -> None
```

**Description:**
Test the StringyMixin for integer enumerations.

    See: databento.common.enum.StringyMixin

#### 8. `test_str_enum_stringy_mixin`

**Signature:**
```python
def test_str_enum_stringy_mixin(enum_type: type[Enum]) -> None
```

**Description:**
Test the StringyMixin for string enumerations.

    See: databento.common.enum.StringyMixin

#### 9. `test_int_flags_stringy_mixin`

**Signature:**
```python
def test_int_flags_stringy_mixin(enum_type: type[Flag]) -> None
```

**Description:**
Test that combinations of int flags are displayed properly.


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

- [databento/**/common_enums.py](../../databento/**/common_enums.py)
- [databento/common/enums.py](../../databento/common/enums.py)
- [databento/common/publishers.py](../../databento/common/publishers.py)

### Folder Context

This file is part of the `tests` directory. See the folder documentation at [folder index](../index.md).


---
## Testing
### Test File Information

This is a test file. It contains **9 test functions**:

- `test_int_enum_string_coercion`: Test the int coercion for integer enumerations.

    See: databento.common.enums
- `test_str_enum_case_coercion`: Test the lowercase name coercion for string enumerations.

    See: databento.co
- `test_enum_name_coercion`: Test that enums can be coerced from the member names.

    This includes case an
- `test_dbn_enum_name_coercion`: Test that DBN enums can be coerced from the member names.

    This includes cas
- `test_enum_none_not_coercible`: Test that None type is not coercible and raises a TypeError.

    See: databento
- `test_dbn_enum_none_not_coercible`: Test that None type is not coercible and raises a TypeError.
- `test_int_enum_stringy_mixin`: Test the StringyMixin for integer enumerations.

    See: databento.common.enum.
- `test_str_enum_stringy_mixin`: Test the StringyMixin for string enumerations.

    See: databento.common.enum.S
- `test_int_flags_stringy_mixin`: Test that combinations of int flags are displayed properly.

### Running Tests

```bash
# Run this specific test file
pytest tests/test_common_enums.py

# Run with verbose output
pytest tests/test_common_enums.py -v

# Run with coverage
pytest tests/test_common_enums.py --cov
```


---
