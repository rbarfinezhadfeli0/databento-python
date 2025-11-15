# Documentation: databento/common/enums.py
**File Path:** `databento/common/enums.py`
**File Size:** 5830 bytes
**Lines of Code:** 245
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
- **Filename:** `enums.py`
- **Extension:** `.py`
- **Directory:** `databento/common`
- **Relative Path:** `databento/common/enums.py`
- **Total Lines:** 245
- **Code Lines:** 186
- **Number of Classes:** 11
- **Number of Functions:** 4
- **Has Type Hints:** Yes
- **Has Docstrings:** Yes
- **Has Async Code:** No
- **Is Test File:** No

---
## Original Source Code
```py
from __future__ import annotations

from enum import Enum
from enum import Flag
from enum import IntFlag
from enum import unique
from typing import Callable
from typing import TypeVar


M = TypeVar("M", bound=Enum)


def coercible(enum_type: type[M]) -> type[M]:
    """
    Decorate coercible enumerations.

    Decorating an Enum class with this function will intercept calls to
    __new__ and perform a type coercion for the passed value. The type conversion
    function is chosen based on the subclass of the Enum type.

    Currently supported subclasses types:
        int
            values are passed to int()
        str
            values are passed to str(), the result is also lowercased

    Parameters
    ----------
    enum_type : EnumMeta
        The deocrated Enum type.

    Returns
    -------
    EnumMeta

    Raises
    ------
    ValueError
        If an invalid value of the Enum is given.

    Notes
    -----
    This decorator makes some assumptions about your Enum class.
        1. Your attribute names are all UPPERCASE
        2. Your attribute values are all lowercase

    """
    _new: Callable[[type[M], object], M] = enum_type.__new__

    def _cast_str(value: object) -> str:
        return str(value).lower()

    coerce_fn: Callable[[object], str | int]
    if issubclass(enum_type, int):
        coerce_fn = int
    elif issubclass(enum_type, str):
        coerce_fn = _cast_str
    else:
        raise TypeError(f"{enum_type} does not a subclass a coercible type.")

    def coerced_new(enum: type[M], value: object) -> M:
        if value is None:
            raise ValueError(
                f"value `{value}` is not coercible to {enum_type.__name__}.",
            )
        try:
            return _new(enum, coerce_fn(value))
        except ValueError:
            name_to_try = str(value).replace(".", "_").replace("-", "_").upper()
            named = enum._member_map_.get(name_to_try)
            if named is not None:
                return named
            enum_values = list(value for value in enum._value2member_map_)

            raise ValueError(
                f"The `{value}` was not a valid value of {enum_type.__name__}"
                f", was '{value}'. Use any of {enum_values}.",
            ) from None

    setattr(enum_type, "__new__", coerced_new)

    return enum_type


class StringyMixin:
    """
    Mixin class for overloading __str__ on Enum types. This will use the
    Enumerations subclass, if any, to modify the behavior of str().

    For subclasses of enum.Flag a comma separated string of names is
    returned. For integer enumerations, the lowercase member name is
    returned. For string enumerations, the value is returned.

    """

    def __str__(self) -> str:
        if isinstance(self, Flag):
            return ", ".join(f.name.lower() for f in self.__class__ if f in self)
        if isinstance(self, int):
            return getattr(self, "name").lower()
        return getattr(self, "value")


@unique
@coercible
class HistoricalGateway(StringyMixin, str, Enum):
    """
    Represents a historical data center gateway location.
    """

    BO1 = "https://hist.databento.com"


@unique
@coercible
class FeedMode(StringyMixin, str, Enum):
    """
    Represents a data feed mode.
    """

    HISTORICAL = "historical"
    HISTORICAL_STREAMING = "historical-streaming"
    LIVE = "live"


@unique
@coercible
class SplitDuration(StringyMixin, str, Enum):
    """
    Represents the duration before splitting for each batched data file.
    """

    DAY = "day"
    WEEK = "week"
    MONTH = "month"
    NONE = "none"


@unique
@coercible
class Packaging(StringyMixin, str, Enum):
    """
    Represents the packaging method for batched data files.
    """

    NONE = "none"
    ZIP = "zip"
    TAR = "tar"


@unique
@coercible
class Delivery(StringyMixin, str, Enum):
    """
    Represents the delivery mechanism for batched data.
    """

    DOWNLOAD = "download"
    S3 = "s3"
    DISK = "disk"


@unique
@coercible
class RollRule(StringyMixin, str, Enum):
    """
    Represents a smart symbology roll rule.
    """

    VOLUME = "volume"
    OPEN_INTEREST = "open_interst"
    CALENDAR = "calendar"


@unique
@coercible
class SymbologyResolution(StringyMixin, str, Enum):
    """
    Status code of symbology resolution.

    - OK: All symbol mappings resolved.
    - PARTIAL: One or more symbols did not resolve on at least one date.
    - NOT_FOUND: One or more symbols where not found on any date in range.

    """

    OK = "ok"
    PARTIAL = "partial"
    NOT_FOUND = "not_found"


@unique
@coercible
# Ignore type to work around mypy bug https://github.com/python/mypy/issues/9319
class RecordFlags(StringyMixin, IntFlag):  # type: ignore
    """
    Represents record flags.

    F_LAST
        Marks the last record in a single event for a given `instrument_id`.
    F_TOB
        Indicates a top-of-book message, not an individual order.
    F_SNAPSHOT
        Message sourced from a replay, such as a snapshot server.
    F_MBP
        Aggregated price level message, not an individual order.
    F_BAD_TS_RECV
        The `ts_recv` value is inaccurate (clock issues or reordering).
    F_MAYBE_BAD_BOOK
        Indicates an unrecoverable gap was detected in the channel.

    Other bits are reserved and have no current meaning.

    """

    F_LAST = 128
    F_TOB = 64
    F_SNAPSHOT = 32
    F_MBP = 16
    F_BAD_TS_RECV = 8
    F_MAYBE_BAD_BOOK = 4


@unique
@coercible
class ReconnectPolicy(StringyMixin, str, Enum):
    """
    Live session reconnection policy.
    """

    NONE = "none"
    RECONNECT = "reconnect"


@unique
@coercible
class PriceType(StringyMixin, str, Enum):
    """
    Price type for DataFrame price fields.
    """

    FIXED = "fixed"
    FLOAT = "float"
    DECIMAL = "decimal"

```

---
## High-Level Overview
### Purpose

This Python module provides core functionality for the databento-python library. ### Key Components

**Classes (11):**
- `StringyMixin`: Mixin class for overloading __str__ on Enum types. This will use the
    Enumerations subclass, if a
- `HistoricalGateway`: Represents a historical data center gateway location.
- `FeedMode`: Represents a data feed mode.
- `SplitDuration`: Represents the duration before splitting for each batched data file.
- `Packaging`: Represents the packaging method for batched data files.
- `Delivery`: Represents the delivery mechanism for batched data.
- `RollRule`: Represents a smart symbology roll rule.
- `SymbologyResolution`: Status code of symbology resolution.

    - OK: All symbol mappings resolved.
    - PARTIAL: One or 
- `RecordFlags`: Class definition
- `ReconnectPolicy`: Live session reconnection policy.
- ... and 1 more classes

**Functions (4):**
- `coercible`: Decorate coercible enumerations.

    Decorating an Enum class with this function will intercept cal
- `_cast_str`: Function definition
- `coerced_new`: Function definition
- `__str__`: Function definition

**Dependencies:** 7 import statements


---
## Detailed Walkthrough
### Imports

The file imports the following dependencies:

```python
from __future__ import annotations
from enum import Enum
from enum import Flag
from enum import IntFlag
from enum import unique
from typing import Callable
from typing import TypeVar
```

### Classes

#### 1. `StringyMixin`

**Description:**
Mixin class for overloading __str__ on Enum types. This will use the
    Enumerations subclass, if any, to modify the behavior of str().

    For subclasses of enum.Flag a comma separated string of names is
    returned. For integer enumerations, the lowercase member name is
    returned. For string enumerations, the value is returned.

#### 2. `HistoricalGateway`

**Decorators:** `unique`, `coercible`

**Description:**
Represents a historical data center gateway location.

#### 3. `FeedMode`

**Decorators:** `unique`, `coercible`

**Description:**
Represents a data feed mode.

#### 4. `SplitDuration`

**Decorators:** `unique`, `coercible`

**Description:**
Represents the duration before splitting for each batched data file.

#### 5. `Packaging`

**Decorators:** `unique`, `coercible`

**Description:**
Represents the packaging method for batched data files.

#### 6. `Delivery`

**Decorators:** `unique`, `coercible`

**Description:**
Represents the delivery mechanism for batched data.

#### 7. `RollRule`

**Decorators:** `unique`, `coercible`

**Description:**
Represents a smart symbology roll rule.

#### 8. `SymbologyResolution`

**Decorators:** `unique`, `coercible`

**Description:**
Status code of symbology resolution.

    - OK: All symbol mappings resolved.
    - PARTIAL: One or more symbols did not resolve on at least one date.
    - NOT_FOUND: One or more symbols where not found on any date in range.

#### 9. `RecordFlags`

**Description:** Class `RecordFlags` (no docstring provided)

#### 10. `ReconnectPolicy`

**Decorators:** `unique`, `coercible`

**Description:**
Live session reconnection policy.

#### 11. `PriceType`

**Decorators:** `unique`, `coercible`

**Description:**
Price type for DataFrame price fields.

### Functions

#### 1. `coercible`

**Signature:**
```python
def coercible(enum_type: type[M]) -> type[M]
```

**Description:**
Decorate coercible enumerations.

    Decorating an Enum class with this function will intercept calls to
    __new__ and perform a type coercion for the passed value. The type conversion
    function is chosen based on the subclass of the Enum type.

    Currently supported subclasses types:
        int
            values are passed to int()
        str
            values are passed to str(), the result is also lowercased

    Parameters
    ----------
    enum_type : EnumMeta
        The deocrated Enum type.

    Returns
    -------
    EnumMeta

    Raises
    ------
    ValueError
        If an invalid value of the Enum is given.

    Notes
    -----
    This decorator makes some assumptions about your Enum class.
        1. Your attribute names are all UPPERCASE
        2. Your attribute values are all lowercase

#### 2. `_cast_str`

**Signature:**
```python
def _cast_str(value: object) -> str
```

**Description:** Function `_cast_str` (no docstring provided)

#### 3. `coerced_new`

**Signature:**
```python
def coerced_new(enum: type[M], value: object) -> M
```

**Description:** Function `coerced_new` (no docstring provided)

#### 4. `__str__`

**Signature:**
```python
def __str__(self) -> str
```

**Description:** Function `__str__` (no docstring provided)

### Constants

- `M`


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

- [tests/**/test_enums.py](../../tests/**/test_enums.py)

### Folder Context

This file is part of the `databento/common` directory. See the folder documentation at [folder index](../index.md).


---
## Testing
### Testing This Module

Tests for this module may be located in:
- `tests/test_enums.py`
- `tests/**/test_*enums*.py`

Run all tests:
```bash
pytest
```


---
