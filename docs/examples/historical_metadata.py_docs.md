# Documentation: examples/historical_metadata.py
**File Path:** `examples/historical_metadata.py`
**File Size:** 342 bytes
**Lines of Code:** 11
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
- **Filename:** `historical_metadata.py`
- **Extension:** `.py`
- **Directory:** `examples`
- **Relative Path:** `examples/historical_metadata.py`
- **Total Lines:** 11
- **Code Lines:** 8
- **Number of Classes:** 0
- **Number of Functions:** 0
- **Has Type Hints:** No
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

    print(client.metadata.list_publishers())
    print(client.metadata.list_datasets())
    print(client.metadata.list_schemas(dataset="GLBX.MDP3"))
    print(client.metadata.list_fields(schema="trades", encoding="dbn"))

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

- [tests/**/test_historical_metadata.py](../../tests/**/test_historical_metadata.py)

### Folder Context

This file is part of the `examples` directory. See the folder documentation at [folder index](../index.md).


---
## Testing
### Testing This Module

Tests for this module may be located in:
- `tests/test_historical_metadata.py`
- `tests/**/test_*historical_metadata*.py`

Run all tests:
```bash
pytest
```


---
