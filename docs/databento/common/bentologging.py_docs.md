# Documentation: databento/common/bentologging.py
**File Path:** `databento/common/bentologging.py`
**File Size:** 912 bytes
**Lines of Code:** 35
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
- **Filename:** `bentologging.py`
- **Extension:** `.py`
- **Directory:** `databento/common`
- **Relative Path:** `databento/common/bentologging.py`
- **Total Lines:** 35
- **Code Lines:** 24
- **Number of Classes:** 0
- **Number of Functions:** 1
- **Has Type Hints:** Yes
- **Has Docstrings:** Yes
- **Has Async Code:** No
- **Is Test File:** No

---
## Original Source Code
```py
from __future__ import annotations

import logging


def enable_logging(level: int | str = logging.INFO) -> None:
    """
    Enable logging for the Databento module. This function should be used for
    simple applications and examples. It is advisable to configure your own
    logging for serious applications.

    Parameters
    ----------
    level : str or int, default 'INFO'
        The log level to configure.

    See Also
    --------
    logging

    """
    # Create a basic formatter
    formatter = logging.Formatter(
        fmt=logging.BASIC_FORMAT,
    )

    # Construct a stream handler for stderr
    handler = logging.StreamHandler()
    handler.setFormatter(formatter)
    handler.setLevel(level=level)

    # Add the handler to the databento logger
    databento_logger = logging.getLogger("databento")
    databento_logger.setLevel(level=level)
    databento_logger.addHandler(handler)

```

---
## High-Level Overview
### Purpose

This Python module provides core functionality for the databento-python library. ### Key Components

**Functions (1):**
- `enable_logging`: Enable logging for the Databento module. This function should be used for
    simple applications an

**Dependencies:** 2 import statements


---
## Detailed Walkthrough
### Imports

The file imports the following dependencies:

```python
from __future__ import annotations
import logging
```

### Functions

#### 1. `enable_logging`

**Signature:**
```python
def enable_logging(level: int | str = logging.INFO) -> None
```

**Description:**
Enable logging for the Databento module. This function should be used for
    simple applications and examples. It is advisable to configure your own
    logging for serious applications.

    Parameters
    ----------
    level : str or int, default 'INFO'
        The log level to configure.

    See Also
    --------
    logging


---
## Usage Examples
No usage examples found. Refer to the source code and related test files.


---
## Performance & Security Notes
No significant security or performance concerns detected.

### Best Practices

- ✓ File uses docstrings for documentation
- ✓ File uses type hints for better code clarity
- ✓ File uses logging instead of print statements


---
## Related Files
### Directly Related Files

- [tests/**/test_bentologging.py](../../tests/**/test_bentologging.py)

### Folder Context

This file is part of the `databento/common` directory. See the folder documentation at [folder index](../index.md).


---
## Testing
### Testing This Module

Tests for this module may be located in:
- `tests/test_bentologging.py`
- `tests/**/test_*bentologging*.py`

Run all tests:
```bash
pytest
```


---
