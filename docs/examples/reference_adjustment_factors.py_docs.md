# Documentation: examples/reference_adjustment_factors.py
**File Path:** `examples/reference_adjustment_factors.py`
**File Size:** 344 bytes
**Lines of Code:** 17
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
- **Filename:** `reference_adjustment_factors.py`
- **Extension:** `.py`
- **Directory:** `examples`
- **Relative Path:** `examples/reference_adjustment_factors.py`
- **Total Lines:** 17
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
from pprint import pprint

import pandas as pd
from databento import Reference


if __name__ == "__main__":
    key = "YOUR_API_KEY"
    client = Reference(key=key)

    response: pd.DataFrame = client.adjustment_factors.get_range(
        symbols="TSLA",
        stype_in="raw_symbol",
        start="2020",
    )

    pprint(response.head())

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
import pandas as pd
from databento import Reference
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

- [tests/**/test_reference_adjustment_factors.py](../../tests/**/test_reference_adjustment_factors.py)

### Folder Context

This file is part of the `examples` directory. See the folder documentation at [folder index](../index.md).


---
## Testing
### Testing This Module

Tests for this module may be located in:
- `tests/test_reference_adjustment_factors.py`
- `tests/**/test_*reference_adjustment_factors*.py`

Run all tests:
```bash
pytest
```


---
