# Documentation: examples/reference_corporate_actions.py
**File Path:** `examples/reference_corporate_actions.py`
**File Size:** 426 bytes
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
- **Filename:** `reference_corporate_actions.py`
- **Extension:** `.py`
- **Directory:** `examples`
- **Relative Path:** `examples/reference_corporate_actions.py`
- **Total Lines:** 20
- **Code Lines:** 15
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

    response: pd.DataFrame = client.corporate_actions.get_range(
        symbols="AAPL,MSFT,TSLA",
        stype_in="raw_symbol",
        start="2023",
        end="2024-04",
        events="DIV,LIQ",
        countries="US",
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

- [tests/**/test_reference_corporate_actions.py](../../tests/**/test_reference_corporate_actions.py)

### Folder Context

This file is part of the `examples` directory. See the folder documentation at [folder index](../index.md).


---
## Testing
### Testing This Module

Tests for this module may be located in:
- `tests/test_reference_corporate_actions.py`
- `tests/**/test_*reference_corporate_actions*.py`

Run all tests:
```bash
pytest
```


---
