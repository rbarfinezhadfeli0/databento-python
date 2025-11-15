# Documentation: databento/common/types.py
**File Path:** `databento/common/types.py`
**File Size:** 2049 bytes
**Lines of Code:** 90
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
- **Filename:** `types.py`
- **Extension:** `.py`
- **Directory:** `databento/common`
- **Relative Path:** `databento/common/types.py`
- **Total Lines:** 90
- **Code Lines:** 72
- **Number of Classes:** 2
- **Number of Functions:** 2
- **Has Type Hints:** Yes
- **Has Docstrings:** Yes
- **Has Async Code:** No
- **Is Test File:** No

---
## Original Source Code
```py
import datetime as dt
from typing import Callable
from typing import Generic
from typing import TypedDict
from typing import TypeVar
from typing import Union

import databento_dbn
import pandas as pd


DBNRecord = Union[
    databento_dbn.BBOMsg,
    databento_dbn.CBBOMsg,
    databento_dbn.CMBP1Msg,
    databento_dbn.MBOMsg,
    databento_dbn.MBP1Msg,
    databento_dbn.MBP10Msg,
    databento_dbn.TradeMsg,
    databento_dbn.OHLCVMsg,
    databento_dbn.ImbalanceMsg,
    databento_dbn.InstrumentDefMsg,
    databento_dbn.InstrumentDefMsgV1,
    databento_dbn.InstrumentDefMsgV3,
    databento_dbn.StatMsg,
    databento_dbn.StatusMsg,
    databento_dbn.SymbolMappingMsg,
    databento_dbn.SymbolMappingMsgV1,
    databento_dbn.SystemMsg,
    databento_dbn.SystemMsgV1,
    databento_dbn.ErrorMsg,
    databento_dbn.ErrorMsgV1,
]

RecordCallback = Callable[[DBNRecord], None]
ExceptionCallback = Callable[[Exception], None]
ReconnectCallback = Callable[[pd.Timestamp, pd.Timestamp], None]

_T = TypeVar("_T")


class Default(Generic[_T]):
    """
    A container for a default value. This is to be used when a callable wants
    to detect if a default parameter value is being used.

    Example
    -------
        def foo(param=Default[int](10)):
            if isinstance(param, Default):
                print(f"param={param.value} (default)")
            else:
                print(f"param={param.value}")

    """

    def __init__(self, value: _T):
        self._value = value

    @property
    def value(self) -> _T:
        """
        The default value.

        Returns
        -------
        _T

        """
        return self._value


class MappingIntervalDict(TypedDict):
    """
    Represents a symbol mapping over a start and end date range interval.

    Parameters
    ----------
    start_date : dt.date
        The start of the mapping period.
    end_date : dt.date
        The end of the mapping period.
    symbol : str
        The symbol value.

    """

    start_date: dt.date
    end_date: dt.date
    symbol: str

```

---
## High-Level Overview
### Purpose

This Python module provides core functionality for the databento-python library. ### Key Components

**Classes (2):**
- `Default`: Class definition
- `MappingIntervalDict`: Represents a symbol mapping over a start and end date range interval.

    Parameters
    ----------

**Functions (2):**
- `__init__`: Function definition
- `value`: The default value.

        Returns
        -------
        _T

**Dependencies:** 8 import statements


---
## Detailed Walkthrough
### Imports

The file imports the following dependencies:

```python
import datetime as dt
from typing import Callable
from typing import Generic
from typing import TypedDict
from typing import TypeVar
from typing import Union
import databento_dbn
import pandas as pd
```

### Classes

#### 1. `Default`

**Description:** Class `Default` (no docstring provided)

#### 2. `MappingIntervalDict`

**Description:**
Represents a symbol mapping over a start and end date range interval.

    Parameters
    ----------
    start_date : dt.date
        The start of the mapping period.
    end_date : dt.date
        The end of the mapping period.
    symbol : str
        The symbol value.

### Functions

#### 1. `__init__`

**Signature:**
```python
def __init__(self, value: _T)
```

**Description:** Function `__init__` (no docstring provided)

#### 2. `value`

**Signature:**
```python
def value(self) -> _T
```

**Description:**
The default value.

        Returns
        -------
        _T

### Constants

- `_T`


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

- [tests/**/test_types.py](../../tests/**/test_types.py)

### Folder Context

This file is part of the `databento/common` directory. See the folder documentation at [folder index](../index.md).


---
## Testing
### Testing This Module

Tests for this module may be located in:
- `tests/test_types.py`
- `tests/**/test_*types*.py`

Run all tests:
```bash
pytest
```


---
