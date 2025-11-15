# Documentation: databento/common/system.py
**File Path:** `databento/common/system.py`
**File Size:** 473 bytes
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
- **Filename:** `system.py`
- **Extension:** `.py`
- **Directory:** `databento/common`
- **Relative Path:** `databento/common/system.py`
- **Total Lines:** 16
- **Code Lines:** 11
- **Number of Classes:** 0
- **Number of Functions:** 0
- **Has Type Hints:** Yes
- **Has Docstrings:** No
- **Has Async Code:** No
- **Is Test File:** No

---
## Original Source Code
```py
import platform
import re
from typing import Final

from databento.version import __version__


TOKEN_PATTERN: Final = re.compile(r"[^a-zA-Z0-9\.]")

PLATFORM_NAME: Final = TOKEN_PATTERN.sub("-", platform.system())
PLATFORM_VERSION: Final = TOKEN_PATTERN.sub("-", platform.release())
PYTHON_VERSION: Final = TOKEN_PATTERN.sub("-", platform.python_version())

USER_AGENT: Final = (
    f"Databento/{__version__} Python/{PYTHON_VERSION} {PLATFORM_NAME}/{PLATFORM_VERSION}"
)

```

---
## High-Level Overview
### Purpose

This Python module provides core functionality for the databento-python library. ### Key Components

**Dependencies:** 4 import statements


---
## Detailed Walkthrough
### Imports

The file imports the following dependencies:

```python
import platform
import re
from typing import Final
from databento.version import __version__
```


---
## Usage Examples
No usage examples found. Refer to the source code and related test files.


---
## Performance & Security Notes
### Security & Performance Concerns

- **Security:** File handles API keys or tokens. Ensure these are not hardcoded.

### Best Practices

- ✓ File imports typing module for advanced type annotations


---
## Related Files
### Directly Related Files

- [databento/version.py](../../databento/version.py)
- [tests/**/test_system.py](../../tests/**/test_system.py)

### Folder Context

This file is part of the `databento/common` directory. See the folder documentation at [folder index](../index.md).


---
## Testing
### Testing This Module

Tests for this module may be located in:
- `tests/test_system.py`
- `tests/**/test_*system*.py`

Run all tests:
```bash
pytest
```


---
