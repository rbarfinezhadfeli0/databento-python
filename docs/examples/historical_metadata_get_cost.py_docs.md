# Documentation: examples/historical_metadata_get_cost.py
**File Path:** `examples/historical_metadata_get_cost.py`
**File Size:** 317 bytes
**Lines of Code:** 16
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
- **Filename:** `historical_metadata_get_cost.py`
- **Extension:** `.py`
- **Directory:** `examples`
- **Relative Path:** `examples/historical_metadata_get_cost.py`
- **Total Lines:** 16
- **Code Lines:** 12
- **Number of Classes:** 0
- **Number of Functions:** 0
- **Has Type Hints:** Yes
- **Has Docstrings:** No
- **Has Async Code:** No
- **Is Test File:** No

---
## Original Source Code
```py
from databento import Historical


if __name__ == "__main__":
    key = "YOUR_API_KEY"
    client = Historical(key=key)

    cost: float = client.metadata.get_cost(
        dataset="GLBX.MDP3",
        symbols="ESM2",
        schema="mbo",
        start="2022-06-10",
        end="2022-06-15",
    )

    print(cost)

```

---
## High-Level Overview
### Purpose

This Python module provides core functionality for the databento-python library. ### Key Components

**Dependencies:** 1 import statements


---
## Detailed Walkthrough
### Imports

The file imports the following dependencies:

```python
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



---
## Related Files
### Directly Related Files

- [tests/**/test_historical_metadata_get_cost.py](../../tests/**/test_historical_metadata_get_cost.py)

### Folder Context

This file is part of the `examples` directory. See the folder documentation at [folder index](../index.md).


---
## Testing
### Testing This Module

Tests for this module may be located in:
- `tests/test_historical_metadata_get_cost.py`
- `tests/**/test_*historical_metadata_get_cost*.py`

Run all tests:
```bash
pytest
```


---
