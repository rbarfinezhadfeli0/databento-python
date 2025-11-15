# Documentation: examples/historical_timeseries_to_file.py
**File Path:** `examples/historical_timeseries_to_file.py`
**File Size:** 618 bytes
**Lines of Code:** 26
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
- **Filename:** `historical_timeseries_to_file.py`
- **Extension:** `.py`
- **Directory:** `examples`
- **Relative Path:** `examples/historical_timeseries_to_file.py`
- **Total Lines:** 26
- **Code Lines:** 18
- **Number of Classes:** 0
- **Number of Functions:** 0
- **Has Type Hints:** Yes
- **Has Docstrings:** No
- **Has Async Code:** No
- **Is Test File:** No

---
## Original Source Code
```py
from pprint import pprint

from databento import DBNStore
from databento import Historical


if __name__ == "__main__":
    key = "YOUR_API_KEY"
    client = Historical(key=key)

    data: DBNStore = client.timeseries.get_range(
        dataset="GLBX.MDP3",
        symbols=["ESM2"],
        schema="trades",
        start="2022-06-10T12:00",
        end="2022-06-10T14:00",
        limit=1000,  # <-- Limiting response to 1000 records only
    )  # -> DBNStore

    path = "my_data.dbn"
    data.to_file(path=path)

    data = DBNStore.from_file(path=path)

    # Data now loaded into memory
    pprint(data.to_df())

```

---
## High-Level Overview
### Purpose

This Python module provides core functionality for the databento-python library. ### Key Components

**Dependencies:** 3 import statements


---
## Detailed Walkthrough
### Imports

The file imports the following dependencies:

```python
from pprint import pprint
from databento import DBNStore
from databento import Historical
```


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

- [tests/**/test_historical_timeseries_to_file.py](../../tests/**/test_historical_timeseries_to_file.py)

### Folder Context

This file is part of the `examples` directory. See the folder documentation at [folder index](../index.md).


---
## Testing
### Testing This Module

Tests for this module may be located in:
- `tests/test_historical_timeseries_to_file.py`
- `tests/**/test_*historical_timeseries_to_file*.py`

Run all tests:
```bash
pytest
```


---
