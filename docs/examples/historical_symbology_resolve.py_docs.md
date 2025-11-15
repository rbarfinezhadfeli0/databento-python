# Documentation: examples/historical_symbology_resolve.py
**File Path:** `examples/historical_symbology_resolve.py`
**File Size:** 438 bytes
**Lines of Code:** 20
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
- **Filename:** `historical_symbology_resolve.py`
- **Extension:** `.py`
- **Directory:** `examples`
- **Relative Path:** `examples/historical_symbology_resolve.py`
- **Total Lines:** 20
- **Code Lines:** 15
- **Number of Classes:** 0
- **Number of Functions:** 0
- **Has Type Hints:** No
- **Has Docstrings:** No
- **Has Async Code:** No
- **Is Test File:** No

---
## Original Source Code
```py
from pprint import pprint

from databento import Historical
from databento import SType


if __name__ == "__main__":
    key = "YOUR_API_KEY"
    client = Historical(key=key)

    response = client.symbology.resolve(
        dataset="GLBX.MDP3",
        symbols=["ESM2"],
        stype_in=SType.RAW_SYMBOL,
        stype_out=SType.INSTRUMENT_ID,
        start_date="2022-06-01",
        end_date="2022-06-30",
    )

    pprint(response)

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
from databento import Historical
from databento import SType
```


---
## Usage Examples
No usage examples found. Refer to the source code and related test files.


---
## Performance & Security Notes
### Security & Performance Concerns

- **Security:** File handles API keys or tokens. Ensure these are not hardcoded.

### Best Practices



---
## Related Files
### Directly Related Files

- [tests/**/test_historical_symbology_resolve.py](../../tests/**/test_historical_symbology_resolve.py)

### Folder Context

This file is part of the `examples` directory. See the folder documentation at [folder index](../index.md).


---
## Testing
### Testing This Module

Tests for this module may be located in:
- `tests/test_historical_symbology_resolve.py`
- `tests/**/test_*historical_symbology_resolve*.py`

Run all tests:
```bash
pytest
```


---
