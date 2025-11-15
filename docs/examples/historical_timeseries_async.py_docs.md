# Documentation: examples/historical_timeseries_async.py
**File Path:** `examples/historical_timeseries_async.py`
**File Size:** 586 bytes
**Lines of Code:** 24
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
- **Filename:** `historical_timeseries_async.py`
- **Extension:** `.py`
- **Directory:** `examples`
- **Relative Path:** `examples/historical_timeseries_async.py`
- **Total Lines:** 24
- **Code Lines:** 18
- **Number of Classes:** 0
- **Number of Functions:** 1
- **Has Type Hints:** Yes
- **Has Docstrings:** No
- **Has Async Code:** Yes
- **Is Test File:** No

---
## Original Source Code
```py
import asyncio
from pprint import pprint

from databento import DBNStore
from databento import Historical


async def example_get_range_async() -> None:
    key = "YOUR_API_KEY"
    client = Historical(key=key)

    data: DBNStore = await client.timeseries.get_range_async(
        dataset="GLBX.MDP3",
        symbols=["ESM2"],
        schema="mbo",
        start="2022-06-10T12:00",
        end="2022-06-10T14:00",
        limit=1000,  # <-- Limiting response to 1000 records only
    )
    pprint(data.to_df())


if __name__ == "__main__":
    asyncio.run(example_get_range_async())

```

---
## High-Level Overview
### Purpose

This Python module provides core functionality for the databento-python library. ### Key Components

**Functions (1):**
- `(async) example_get_range_async`: Function definition

**Dependencies:** 4 import statements


---
## Detailed Walkthrough
### Imports

The file imports the following dependencies:

```python
import asyncio
from pprint import pprint
from databento import DBNStore
from databento import Historical
```

### Functions

#### 1. `example_get_range_async` (async)

**Signature:**
```python
async def example_get_range_async() -> None
```

**Description:** Function `example_get_range_async` (no docstring provided)


---
## Usage Examples
No usage examples found. Refer to the source code and related test files.


---
## Performance & Security Notes
### Security & Performance Concerns

- **Security:** File handles API keys or tokens. Ensure these are not hardcoded.

### Best Practices

- ✓ File uses type hints for better code clarity


---
## Related Files
### Directly Related Files

- [tests/**/test_historical_timeseries_async.py](../../tests/**/test_historical_timeseries_async.py)

### Folder Context

This file is part of the `examples` directory. See the folder documentation at [folder index](../index.md).


---
## Testing
### Testing This Module

Tests for this module may be located in:
- `tests/test_historical_timeseries_async.py`
- `tests/**/test_*historical_timeseries_async*.py`

Run all tests:
```bash
pytest
```


---
