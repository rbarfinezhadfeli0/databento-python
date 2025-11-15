# Documentation: databento/historical/api/symbology.py
**File Path:** `databento/historical/api/symbology.py`
**File Size:** 2955 bytes
**Lines of Code:** 82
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
- **Filename:** `symbology.py`
- **Extension:** `.py`
- **Directory:** `databento/historical/api`
- **Relative Path:** `databento/historical/api/symbology.py`
- **Total Lines:** 82
- **Code Lines:** 69
- **Number of Classes:** 1
- **Number of Functions:** 2
- **Has Type Hints:** Yes
- **Has Docstrings:** Yes
- **Has Async Code:** No
- **Is Test File:** No

---
## Original Source Code
```py
from __future__ import annotations

from collections.abc import Iterable
from datetime import date
from typing import Any

from databento_dbn import SType
from requests import Response

from databento.common import API_VERSION
from databento.common.http import BentoHttpAPI
from databento.common.parsing import datetime_to_date_string
from databento.common.parsing import optional_date_to_string
from databento.common.parsing import optional_symbols_list_to_list
from databento.common.publishers import Dataset
from databento.common.validation import validate_enum
from databento.common.validation import validate_semantic_string


class SymbologyHttpAPI(BentoHttpAPI):
    """
    Provides request methods for the symbology HTTP API endpoints.
    """

    def __init__(self, key: str, gateway: str) -> None:
        super().__init__(key=key, gateway=gateway)
        self._base_url = gateway + f"/v{API_VERSION}/symbology"

    def resolve(
        self,
        dataset: Dataset | str,
        symbols: Iterable[str | int] | str | int,
        stype_in: SType | str,
        stype_out: SType | str,
        start_date: date | str,
        end_date: date | str | None = None,
    ) -> dict[str, Any]:
        """
        Request symbology mappings resolution from Databento.

        Makes a `POST /symbology.resolve` HTTP request.

        Parameters
        ----------
        dataset : Dataset or str
            The dataset code (string identifier) for the request.
        symbols : Iterable[str | int] or str or int, optional
            The symbols to resolve. Takes up to 2,000 symbols per request.
        stype_in : SType or str, default 'raw_symbol'
            The input symbology type to resolve from.
        stype_out : SType or str, default 'instrument_id'
            The output symbology type to resolve to.
        start_date : date or str
            The start date (UTC) of the request time range (inclusive).
        end_date : date or str, optional
            The end date (UTC) of the request time range (exclusive).

        Returns
        -------
        dict[str, Any]
            A result including a map of input symbol to output symbol across a
            date range.

        """
        stype_in_valid = validate_enum(stype_in, SType, "stype_in")
        symbols_list = optional_symbols_list_to_list(symbols, stype_in_valid)
        data: dict[str, object | None] = {
            "dataset": validate_semantic_string(dataset, "dataset"),
            "symbols": ",".join(symbols_list),
            "stype_in": str(stype_in_valid),
            "stype_out": str(validate_enum(stype_out, SType, "stype_out")),
            "start_date": datetime_to_date_string(start_date),
            "end_date": optional_date_to_string(end_date),
        }

        response: Response = self._post(
            url=self._base_url + ".resolve",
            data=data,
            basic_auth=True,
        )

        return response.json()

```

---
## High-Level Overview
### Purpose

This file contains **API endpoint definitions** and request handlers. It implements the communication layer between the client and databento services.

### Key Components

**Classes (1):**
- `SymbologyHttpAPI`: Provides request methods for the symbology HTTP API endpoints.

**Functions (2):**
- `__init__`: Function definition
- `resolve`: Request symbology mappings resolution from Databento.

        Makes a `POST /symbology.resolve` HTT

**Dependencies:** 14 import statements


---
## Detailed Walkthrough
### Imports

The file imports the following dependencies:

```python
from __future__ import annotations
from collections.abc import Iterable
from datetime import date
from typing import Any
from databento_dbn import SType
from requests import Response
from databento.common import API_VERSION
from databento.common.http import BentoHttpAPI
from databento.common.parsing import datetime_to_date_string
from databento.common.parsing import optional_date_to_string
from databento.common.parsing import optional_symbols_list_to_list
from databento.common.publishers import Dataset
from databento.common.validation import validate_enum
from databento.common.validation import validate_semantic_string
```

### Classes

#### 1. `SymbologyHttpAPI`

**Description:**
Provides request methods for the symbology HTTP API endpoints.

### Functions

#### 1. `__init__`

**Signature:**
```python
def __init__(self, key: str, gateway: str) -> None
```

**Description:** Function `__init__` (no docstring provided)

#### 2. `resolve`

**Signature:**
```python
def resolve(
        self,
        dataset: Dataset | str,
        symbols: Iterable[str | int] | str | int,
        stype_in: SType | str,
        stype_out: SType | str,
        start_date: date | str,
        end_date: date | str | None = None,
    ) -> dict[str, Any]
```

**Description:**
Request symbology mappings resolution from Databento.

        Makes a `POST /symbology.resolve` HTTP request.

        Parameters
        ----------
        dataset : Dataset or str
            The dataset code (string identifier) for the request.
        symbols : Iterable[str | int] or str or int, optional
            The symbols to resolve. Takes up to 2,000 symbols per request.
        stype_in : SType or str, default 'raw_symbol'
            The input symbology type to resolve from.
        stype_out : SType or str, default 'instrument_id'
            The output symbology type to resolve to.
        start_date : date or str
            The start date (UTC) of the request time range (inclusive).
        end_date : date or str, optional
            The end date (UTC) of the request time range (exclusive).

        Returns
        -------
        dict[str, Any]
            A result including a map of input symbol to output symbol across a
            date range.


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

- [databento/common.py](../../databento/common.py)
- [databento/common/http.py](../../databento/common/http.py)
- [databento/common/parsing.py](../../databento/common/parsing.py)
- [databento/common/publishers.py](../../databento/common/publishers.py)
- [databento/common/validation.py](../../databento/common/validation.py)
- [tests/**/test_symbology.py](../../tests/**/test_symbology.py)

### Folder Context

This file is part of the `databento/historical/api` directory. See the folder documentation at [folder index](../index.md).


---
## Testing
### Testing This Module

Tests for this module may be located in:
- `tests/test_symbology.py`
- `tests/**/test_*symbology*.py`

Run all tests:
```bash
pytest
```


---
